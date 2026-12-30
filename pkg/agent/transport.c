// macOS bridge. Blood's IoChild does not expose a pollable stdout handle.
// A kqueue lets Shell.fd watch stdout, a back-pressured stdin or a replay timer.
#include <Availability.h>
#include <crt_externs.h>
#include <dispatch/dispatch.h>
#include <errno.h>
#include <fcntl.h>
#include <signal.h>
#include <spawn.h>
#include <stdint.h>
#include <string.h>
#include <sys/event.h>
#include <sys/wait.h>
#include <unistd.h>

typedef struct { int queue, input, output, pid; } Transport;

static int watch(int queue, int fd, int filter, int flags, int delay) {
    struct kevent change;
    EV_SET(&change, fd, filter, EV_ADD | flags, 0, delay, NULL);
    return kevent(queue, &change, 1, NULL, 0, NULL);
}

int suture_agent_timer(Transport *t, int ms) {
    if (t->queue < 0) {
        t->queue = kqueue();
        if (t->queue < 0) return errno;
        fcntl(t->queue, F_SETFD, FD_CLOEXEC);
    }
    if (watch(t->queue, 1, EVFILT_TIMER, EV_ONESHOT, ms) < 0) return errno;
    return 0;
}

// The caller passes a sequence of terminated arguments. No shell expansion.
int suture_agent_spawn(Transport *t, const char *cwd, const char *args, size_t len) {
    char *argv[32] = {0};
    if (!len || args[len - 1]) return EINVAL;
    for (size_t i = 0, n = 0; i < len; i += strlen(args + i) + 1) {
        if (n == 31) return E2BIG;
        argv[n++] = (char *)args + i;
    }
    int in[2] = {-1,-1}, out[2] = {-1,-1}, rc;
    posix_spawn_file_actions_t actions;
    posix_spawnattr_t attr;
    if ((rc = posix_spawn_file_actions_init(&actions))) return rc;
    if ((rc = posix_spawnattr_init(&attr))) {
        posix_spawn_file_actions_destroy(&actions);
        return rc;
    }
    if (pipe(in) || pipe(out) || (t->queue = kqueue()) < 0 ||
        fcntl(t->queue, F_SETFD, FD_CLOEXEC) < 0 ||
        fcntl(in[1], F_SETFD, FD_CLOEXEC) < 0 ||
        fcntl(out[0], F_SETFD, FD_CLOEXEC) < 0 ||
        fcntl(in[1], F_SETFL, O_NONBLOCK) < 0 ||
        fcntl(in[1], F_SETNOSIGPIPE, 1) < 0 ||
        fcntl(out[0], F_SETFL, O_NONBLOCK) < 0 ||
        watch(t->queue, out[0], EVFILT_READ, 0, 0) < 0) {
        rc = errno;
        goto done;
    }
    if ((rc = posix_spawnattr_setflags(&attr, POSIX_SPAWN_SETPGROUP | POSIX_SPAWN_CLOEXEC_DEFAULT)) ||
        (rc = posix_spawnattr_setpgroup(&attr, 0)) ||
#if __MAC_OS_X_VERSION_MIN_REQUIRED >= 260000
        (rc = posix_spawn_file_actions_addchdir(&actions, cwd)) ||
#else
        (rc = posix_spawn_file_actions_addchdir_np(&actions, cwd)) ||
#endif
        (rc = posix_spawn_file_actions_adddup2(&actions, in[0], STDIN_FILENO)) ||
        (rc = posix_spawn_file_actions_adddup2(&actions, out[1], STDOUT_FILENO)) ||
        (rc = posix_spawn_file_actions_addopen(&actions, STDERR_FILENO, "/dev/null", O_WRONLY, 0)))
        goto done;
    rc = posix_spawnp(&t->pid, argv[0], &actions, &attr, argv, *_NSGetEnviron());
done:
    posix_spawnattr_destroy(&attr);
    posix_spawn_file_actions_destroy(&actions);
    if (in[0] >= 0) close(in[0]);
    if (out[1] >= 0) close(out[1]);
    if (rc) {
        if (in[1] >= 0) close(in[1]);
        if (out[0] >= 0) close(out[0]);
        if (t->queue >= 0) close(t->queue);
    } else {
        t->input = in[1];
        t->output = out[0];
    }
    return rc;
}

int suture_agent_ready(const Transport *t) {
    struct timespec zero = {0,0};
    struct kevent events[2];
    int n;
    do n = kevent(t->queue, NULL, 0, events, 2, &zero); while (n < 0 && errno == EINTR);
    return n;
}

int suture_agent_read(const Transport *t, void *dst, size_t len) {
    ssize_t n;
    do n = read(t->output, dst, len); while (n < 0 && errno == EINTR);
    return n < 0 && errno == EAGAIN ? -2 : (int)n;
}

int suture_agent_write(const Transport *t, const void *src, size_t len) {
    ssize_t n;
    do n = write(t->input, src, len); while (n < 0 && errno == EINTR);
    if (n < 0 && errno == EAGAIN) {
        return watch(t->queue, t->input, EVFILT_WRITE, EV_ONESHOT, 0);
    }
    return (int)n;
}

// Keep the process group owned until waitpid. Give the CLI time to persist
// the turn after EOF. Never wait for a child on the window thread.
static void reap(void *ctx) {
    pid_t pid = (pid_t)(intptr_t)ctx;
    for (int i = 0; i < 100; ++i) {
        pid_t r = waitpid(pid, NULL, WNOHANG);
        if (r == pid || (r < 0 && errno == ECHILD)) return;
        usleep(20000);
    }
    kill(-pid, SIGKILL);
    while (waitpid(pid, NULL, 0) < 0 && errno == EINTR) {}
}

void suture_agent_close(const Transport *t, int cancel) {
    if (t->queue >= 0) close(t->queue);
    if (t->input >= 0) close(t->input);
    if (t->output >= 0) close(t->output);
    if (t->pid > 0) {
        if (cancel) kill(-t->pid, SIGTERM);
        dispatch_async_f(dispatch_get_global_queue(QOS_CLASS_UTILITY, 0), (void *)(intptr_t)t->pid, reap);
    }
}

void suture_agent_stop(const Transport *t) {
    if (t->pid > 0) kill(-t->pid, SIGTERM);
}

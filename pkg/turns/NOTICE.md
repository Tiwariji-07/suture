# Notice

The package `suture.turns` is a port of logic from T3 Code. The Blood code is new. The rules that it follows, the texts that it shows and the test cases that check it come from T3 Code.

- Project: T3 Code, <https://github.com/pingdotgg/t3code>
- Commit: `edfaf0103da478655746a6cfa63ad30ebb79c785`
- License: MIT

## Source files

Rules, from `apps/server/src/orchestration-v2/`:

- `Orchestrator.ts`: `dispatchMessage`, `dispatchSteerIntoRun`, `dispatchThreadStop`, `dispatchRunInterrupt`, `holdStoppedThread`, `settleInterruptedRun`, `startNextQueuedRunOnce`, `nextQueuedRun`, `dispatchRuntimeRequestRespond`, `dispatchRuntimeRequestDeliveryFail`, `dispatchQueuedMessagePromoteToSteer`, `dispatchQueuedRunReorder`, `dispatchQueuedRunCancel`, `dispatchQueuedRunEdit`, `dispatchThreadMutation`, `dispatchOnce`, `ensureWithinTurnInputLimit`, `hasTitleSetBeforeFirstMessage`
- `CommandPolicy.ts`
- `QueuedRunOrder.ts`
- `ProviderSessionTransitionPolicy.ts`
- `ProviderSessionManager.ts`
- `ProviderTurnStartService.ts`
- `ProviderTurnControlService.ts`
- `RunExecutionService.ts`
- `RunFinalizationService.ts`
- `runInterruptResult.ts`
- `RuntimeRequestService.ts`
- `ProviderEventIngestor.ts`
- `ProviderRuntimeRecoveryService.ts`
- `ThreadManagementService.ts`
- `restartSteerPrompt.ts`
- `UserFacingErrors.ts`
- `placeholderThreadTitle.ts`

Rules and texts from other folders:

- `packages/contracts/src/orchestrationV2.ts`, `packages/contracts/src/chatAttachment.ts`, `packages/contracts/src/model.ts`
- `packages/provider-core/src/server/failure.ts`
- `packages/shared/src/composerTrigger.ts`, `packages/shared/src/String.ts`
- `packages/client-runtime/src/operations/commands.ts`, `packages/client-runtime/src/operations/threadTitle.ts`

Test cases:

- `apps/server/stories/SteeringAndStop.story.ts`, `QueueAndHolds.story.ts`, `RunExecution.story.ts`, `ProviderEventIngestor.story.ts`, `ProviderSessions.story.ts`, `ThreadLifecycle.story.ts`, `RestartAndRecovery.story.ts`
- `apps/server/src/orchestration-v2/CommandPolicy.test.ts`, `QueuedRunOrder.test.ts`, `ProviderSessionTransitionPolicy.test.ts`

`RULES.md` gives the source of each rule and the places where Suture differs.

## License of T3 Code

MIT License

Copyright (c) 2026 T3 Tools Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

# Tasks: Console Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Included as requested in feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan (src/models, src/services, src/cli, src/lib, tests/unit, tests/integration)
- [x] T002 Initialize Python project with requirements.txt
- [x] T003 [P] Configure linting and formatting tools

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T010 [P] Create Task model in src/models/task.py
- [x] T011 [P] Create TodoService in src/services/todo_service.py
- [x] T012 [P] Create utility functions in src/lib/utils.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list and view all existing tasks

**Independent Test**: The application allows users to add a new task via command-line input and displays all tasks when requested, demonstrating the basic functionality of the todo system.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T020 [P] [US1] Unit test for Task model in tests/unit/test_task.py
- [x] T021 [P] [US1] Unit test for TodoService add/view operations in tests/unit/test_todo_service.py
- [x] T022 [P] [US1] Integration test for CLI add/view commands in tests/integration/test_cli.py

### Implementation for User Story 1

- [x] T023 [US1] Implement CLI interface for adding tasks in src/cli/main.py
- [x] T024 [US1] Implement CLI interface for viewing tasks in src/cli/main.py
- [x] T025 [US1] Add validation and error handling for add/view operations
- [x] T026 [US1] Add logging for user story 1 operations

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Update and Delete Tasks (Priority: P2)

**Goal**: Enable users to update existing tasks and delete completed or unwanted tasks

**Independent Test**: The application allows users to modify the content of an existing task or remove it entirely from the list.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T030 [P] [US2] Unit test for TodoService update/delete operations in tests/unit/test_todo_service.py
- [x] T031 [P] [US2] Integration test for CLI update/delete commands in tests/integration/test_cli.py

### Implementation for User Story 2

- [x] T032 [US2] Extend CLI interface for updating tasks in src/cli/main.py
- [x] T033 [US2] Extend CLI interface for deleting tasks in src/cli/main.py
- [x] T034 [US2] Extend TodoService with update/delete operations in src/services/todo_service.py
- [x] T035 [US2] Add validation and error handling for update/delete operations
- [x] T036 [US2] Add logging for user story 2 operations

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks as Complete (Priority: P3)

**Goal**: Enable users to mark tasks as complete to track progress

**Independent Test**: The application allows users to mark specific tasks as complete and display their status appropriately.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T040 [P] [US3] Unit test for TodoService mark complete operations in tests/unit/test_todo_service.py
- [x] T041 [P] [US3] Integration test for CLI mark complete commands in tests/integration/test_cli.py

### Implementation for User Story 3

- [x] T042 [US3] Extend CLI interface for marking tasks as complete in src/cli/main.py
- [x] T043 [US3] Extend TodoService with mark complete/incomplete operations in src/services/todo_service.py
- [x] T044 [US3] Add validation and error handling for mark complete operations
- [x] T045 [US3] Add logging for user story 3 operations

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T050 [P] Documentation updates in README.md
- [x] T051 Code cleanup and refactoring
- [x] T052 Performance optimization across all stories
- [x] T053 [P] Additional unit tests in tests/unit/
- [x] T054 Security hardening
- [x] T055 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task model in tests/unit/test_task.py"
Task: "Unit test for TodoService add/view operations in tests/unit/test_todo_service.py"
Task: "Integration test for CLI add/view commands in tests/integration/test_cli.py"

# Launch all implementation tasks for User Story 1 together:
Task: "Implement CLI interface for adding tasks in src/cli/main.py"
Task: "Implement CLI interface for viewing tasks in src/cli/main.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
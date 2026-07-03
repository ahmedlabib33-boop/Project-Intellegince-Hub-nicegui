# Database Schema

The additive NiceGUI app reads the existing SQLite files without destructive migration.

## Primary Database

`construction_system.db`

Important tables found during audit:

- `projects`
- `wbs`
- `activities`
- `progress_updates`
- `cost_items`
- `contracts`
- `change_orders`
- `claims`
- `payments`
- `delay_events`
- `risks`
- `milestones`
- contract/claims intelligence tables
- `generated_outputs`
- `ai_runs`

The NiceGUI data-quality page reads schema and row counts through `SQLiteRepository`.

## Auth Database

`runtime/project_intelligence_hub_mobile_auth.sqlite`

Main table: `users`.

## Problem Solving History

`storage/problem_solving_history.sqlite`

Main table: `problem_solving_history`.


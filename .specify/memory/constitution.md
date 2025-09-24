<!--
Sync Impact Report:
- Version change: Initial → 1.0.0 (new constitution)
- Added sections: Core Principles, Testing Standards, Performance Requirements, Development Workflow, Governance
- Added principles: Code Quality Standards, Testing-First Development, User Experience Consistency, Performance Excellence, Observability
- Templates requiring updates: ✅ updated during consistency check
- Follow-up TODOs: None
-->

# Hikyuu Quant Framework Constitution

## Core Principles

### I. Code Quality Standards
Code MUST maintain high quality standards to ensure reliability and maintainability of the quantitative trading framework. All code MUST be clean, well-structured, and follow established patterns. Type hints are MANDATORY for Python code. Code duplication MUST be eliminated. Complex logic MUST be broken down into smaller, testable units.

**Rationale**: Financial algorithms require absolute reliability; poor code quality can lead to trading losses and system failures.

### II. Testing-First Development (NON-NEGOTIABLE)
All features MUST follow Test-Driven Development (TDD). Tests MUST be written before implementation and MUST fail initially. Unit tests are MANDATORY for all business logic. Integration tests are REQUIRED for all external dependencies (databases, APIs, data sources). Performance tests are REQUIRED for all computational algorithms.

**Rationale**: Quantitative trading systems cannot afford bugs in production; comprehensive testing prevents financial losses and ensures algorithm correctness.

### III. User Experience Consistency
All user interfaces (CLI, Python API, documentation) MUST maintain consistent patterns and conventions. Error messages MUST be clear and actionable. API interfaces MUST be intuitive and follow predictable naming conventions. Documentation MUST include working examples for all features.

**Rationale**: Consistent UX reduces learning curve and prevents user errors that could impact trading decisions.

### IV. Performance Excellence
All algorithmic components MUST meet performance benchmarks: <1s for portfolio calculations, <10ms for indicator computations, <100ms for data retrieval operations. Memory usage MUST be optimized for large datasets. CPU-intensive operations MUST support parallel execution where possible.

**Rationale**: Trading systems require real-time performance; slow algorithms can miss trading opportunities and reduce profitability.

### V. Observability
All operations MUST include structured logging with appropriate levels (DEBUG, INFO, WARN, ERROR). Performance metrics MUST be captured for critical paths. System health indicators MUST be exposed. Error tracking MUST include sufficient context for debugging.

**Rationale**: Production trading systems require comprehensive monitoring to detect issues before they impact trading performance.

## Testing Standards

All code MUST include comprehensive test coverage with minimum 90% line coverage. Tests MUST cover both success and failure scenarios. Financial calculations MUST include boundary condition testing. All external dependencies MUST be mocked in unit tests. Integration tests MUST validate end-to-end workflows.

## Performance Requirements

System MUST support processing of 10+ million daily K-line records within acceptable time limits. Memory usage MUST remain stable during long-running backtests. All database queries MUST be optimized and indexed appropriately. CPU utilization MUST be efficiently distributed across available cores.

## Development Workflow

All changes MUST go through code review process. Breaking changes MUST include migration guides. Version updates MUST follow semantic versioning (MAJOR.MINOR.PATCH). All releases MUST include performance regression testing. Documentation updates are MANDATORY for API changes.

## Governance

Constitution supersedes all other development practices. Amendments require community discussion and approval. All pull requests MUST verify compliance with constitutional principles. Complexity additions MUST be justified with clear business value. Non-compliance issues MUST be addressed before merge approval.

Use `.specify/templates/` for implementation guidance and `.specify/scripts/bash/` for automation tools.

**Version**: 1.0.0 | **Ratified**: 2025-09-24 | **Last Amended**: 2025-09-24
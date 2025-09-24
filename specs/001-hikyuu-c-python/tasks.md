# Tasks: Pure Python Hikyuu Framework

**Input**: Design documents from `/Users/zhenkunliu/project/hikyuu-python/hikyuu-python/specs/001-hikyuu-c-python/`
**Prerequisites**: plan.md (required), migration_plan.md, spec.md

## Execution Flow (main)
```
1. Load migration_plan.md and spec.md from repository root
   → Extract: 9-phase migration strategy, dependencies, success criteria
2. Generate tasks by phase with fine-grained decomposition:
   → Phase 1: Core data structures (Layer 1 - KRecord, KData, Stock)
   → Phase 2: Basic indicators (Layer 2 - MA, EMA, statistical indicators)
   → Phase 3: Complex indicators (Layer 2 - MACD, RSI, trend indicators)
   → Phase 4-9: Progressive implementation following dependency chain
3. Apply task rules:
   → Sequential dependencies: Layer 0 → 1 → 2 → 3 → 4
   → Parallel opportunities: Same-layer components with different files
   → TDD approach: Tests before implementation
4. Number tasks sequentially (T001, T002...)
5. Generate dependency graph and parallel execution examples
6. Validate completeness against constitutional requirements
```

## Format: `[ID] [P?] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions
- Dependencies clearly marked

## Path Conventions
- **Pure Python project**: `hikyuu_pure/`, `tests/` at repository root
- **Legacy compatibility**: `hikyuu_compat/` for API compatibility layer
- **Performance**: `hikyuu_accel/` for Numba/Cython optimizations

---

## Phase 1: Project Setup & Infrastructure

- [x] **T001** Create pure Python package structure
  - Create `hikyuu_pure/` main package directory
  - Create `hikyuu_pure/{core,indicator,trade_sys,data_driver,utilities}/` subpackages
  - Create `tests/{unit,integration,performance}/` test structure
  - Create `examples/`, `docs/` directories
  - Files: `hikyuu_pure/__init__.py`, `setup.py`, `pyproject.toml`

- [x] **T002** [P] Setup development environment configuration
  - Create `requirements.txt` with numpy, pandas, numba, pytest dependencies
  - Create `requirements-dev.txt` with development tools
  - Create `.python-version` specifying Python 3.8+
  - Create `tox.ini` for multi-Python testing
  - Files: `requirements.txt`, `requirements-dev.txt`, `.python-version`, `tox.ini`

- [ ] **T003** [P] Configure code quality tools
  - Create `.pre-commit-config.yaml` with black, isort, flake8
  - Create `pyproject.toml` with tool configurations
  - Create `.github/workflows/ci.yml` for CI pipeline
  - Files: `.pre-commit-config.yaml`, `pyproject.toml`, `.github/workflows/ci.yml`

---

## Phase 2: Core Data Structures (Layer 1) - TDD Approach

### 2.1 Test-First Development (MUST COMPLETE BEFORE 2.2)
**CRITICAL: These tests MUST be written and MUST FAIL before ANY implementation**

- [ ] **T004** [P] Unit tests for Datetime utilities
  - Test datetime parsing, formatting, timezone handling
  - Test trading calendar functionality (working days, holidays)
  - Test date arithmetic and comparisons
  - File: `tests/unit/utilities/test_datetime.py`

- [ ] **T005** [P] Unit tests for KRecord data structure
  - Test KRecord creation with OHLCV data
  - Test data validation and type checking
  - Test serialization/deserialization
  - Test edge cases (missing data, invalid values)
  - File: `tests/unit/core/test_krecord.py`

- [ ] **T006** [P] Unit tests for KData container
  - Test KData creation from arrays and lists
  - Test indexing, slicing, iteration operations
  - Test data append, extend, insert operations
  - Test numpy array integration and performance
  - File: `tests/unit/core/test_kdata.py`

- [ ] **T007** [P] Unit tests for Stock metadata
  - Test stock creation with market info
  - Test stock code validation and normalization
  - Test market info handling (SH, SZ, etc.)
  - Test stock data loading interface
  - File: `tests/unit/core/test_stock.py`

- [ ] **T008** [P] Integration tests for core data flow
  - Test datetime → KRecord → KData → Stock data pipeline
  - Test memory usage with large datasets (1M records)
  - Test API compatibility with existing hikyuu interface
  - File: `tests/integration/test_core_data_flow.py`

### 2.2 Core Implementation (ONLY after tests are failing)

- [ ] **T009** Implement Datetime utilities class
  - Create `Datetime` class with parsing, formatting capabilities
  - Implement trading calendar with Chinese market holidays
  - Add timezone support and date arithmetic
  - Dependencies: None
  - File: `hikyuu_pure/utilities/datetime.py`

- [ ] **T010** Implement KRecord data structure
  - Create `KRecord` dataclass with datetime, OHLCV fields
  - Add data validation and type hints
  - Implement `__str__`, `__repr__`, comparison methods
  - Dependencies: T009 (Datetime)
  - File: `hikyuu_pure/core/krecord.py`

- [ ] **T011** Implement KData container class
  - Create `KData` class wrapping numpy structured arrays
  - Implement indexing, slicing with `__getitem__`, `__setitem__`
  - Add iteration support with `__iter__`, `__len__`
  - Implement data manipulation methods (append, extend)
  - Dependencies: T010 (KRecord)
  - File: `hikyuu_pure/core/kdata.py`

- [ ] **T012** [P] Implement Stock metadata class
  - Create `Stock` class with market info, code validation
  - Add stock type detection (A股, 指数, 基金)
  - Implement data loading interface placeholder
  - Dependencies: T011 (KData)
  - File: `hikyuu_pure/core/stock.py`

- [ ] **T013** [P] Implement StockManager and MarketInfo
  - Create `MarketInfo` class for market parameters
  - Create `StockManager` singleton for stock registry
  - Add stock lookup and management methods
  - Dependencies: T012 (Stock)
  - Files: `hikyuu_pure/core/market_info.py`, `hikyuu_pure/core/stock_manager.py`

---

## Phase 3: Basic Indicators (Layer 2) - Foundation Algorithms

### 3.1 Indicator Framework Tests (MUST COMPLETE BEFORE 3.2)

- [ ] **T014** [P] Unit tests for indicator base classes
  - Test `IndicatorBase` abstract interface
  - Test parameter validation and type checking
  - Test result caching and invalidation
  - File: `tests/unit/indicator/test_indicator_base.py`

- [ ] **T015** [P] Mathematical accuracy tests for moving averages
  - Test MA, EMA, WMA against known reference values
  - Test edge cases (insufficient data, NaN handling)
  - Test parameter validation (period <= data length)
  - File: `tests/unit/indicator/test_moving_averages.py`

- [ ] **T016** [P] Mathematical accuracy tests for statistical indicators
  - Test STDEV, VAR, CORR against scipy/numpy references
  - Test numerical stability with large datasets
  - Test rolling window calculations
  - File: `tests/unit/indicator/test_statistical.py`

- [ ] **T017** [P] Performance benchmarks for basic indicators
  - Test calculation time < 10ms for 100K data points
  - Test memory usage scaling
  - Test vectorization efficiency
  - File: `tests/performance/test_basic_indicators_perf.py`

### 3.2 Basic Indicator Implementation

- [ ] **T018** Implement indicator base classes and framework
  - Create `IndicatorBase` abstract class with calculation interface
  - Create `IndicatorParam` class for parameter management
  - Add result caching and dependency tracking
  - Dependencies: T011 (KData)
  - File: `hikyuu_pure/indicator/indicator_base.py`

- [ ] **T019** [P] Implement Simple Moving Average (MA)
  - Create `MA` class inheriting from `IndicatorBase`
  - Implement efficient numpy-based calculation
  - Add parameter validation (period > 0)
  - Dependencies: T018 (IndicatorBase)
  - File: `hikyuu_pure/indicator/ma.py`

- [ ] **T020** [P] Implement Exponential Moving Average (EMA)
  - Create `EMA` class with alpha parameter calculation
  - Implement iterative and vectorized calculation methods
  - Add warmup period handling
  - Dependencies: T018 (IndicatorBase)
  - File: `hikyuu_pure/indicator/ema.py`

- [ ] **T021** [P] Implement Weighted Moving Average (WMA)
  - Create `WMA` class with linear weight calculation
  - Optimize for large periods using convolution
  - Dependencies: T018 (IndicatorBase)
  - File: `hikyuu_pure/indicator/wma.py`

- [ ] **T022** [P] Implement Standard Deviation (STDEV)
  - Create `STDEV` class with rolling window calculation
  - Implement both population and sample standard deviation
  - Use numerical stable algorithm (Welford's method)
  - Dependencies: T018 (IndicatorBase)
  - File: `hikyuu_pure/indicator/stdev.py`

- [ ] **T023** [P] Implement Variance (VAR) and Correlation (CORR)
  - Create `VAR` class building on STDEV implementation
  - Create `CORR` class for two-series correlation
  - Implement rolling correlation with configurable window
  - Dependencies: T022 (STDEV)
  - Files: `hikyuu_pure/indicator/var.py`, `hikyuu_pure/indicator/corr.py`

- [ ] **T024** [P] Implement price transform indicators (ROC, DIFF, REF)
  - Create `ROC` (Rate of Change) with percentage calculation
  - Create `DIFF` for simple differences
  - Create `REF` for historical reference values
  - Dependencies: T018 (IndicatorBase)
  - Files: `hikyuu_pure/indicator/roc.py`, `hikyuu_pure/indicator/diff.py`, `hikyuu_pure/indicator/ref.py`

---

## Phase 4: Complex Indicators (Layer 2) - Advanced Algorithms

### 4.1 Complex Indicator Tests (MUST COMPLETE BEFORE 4.2)

- [ ] **T025** [P] Unit tests for trend indicators
  - Test MACD signal line crossovers and histogram
  - Test Bollinger Bands width and squeeze detection
  - Test SAR reversal points and trend detection
  - File: `tests/unit/indicator/test_trend_indicators.py`

- [ ] **T026** [P] Unit tests for oscillator indicators
  - Test RSI overbought/oversold levels (30/70)
  - Test KDJ %K, %D crossovers and divergences
  - Test CCI commodity channel calculations
  - File: `tests/unit/indicator/test_oscillators.py`

- [ ] **T027** [P] Volume indicator accuracy tests
  - Test OBV (On-Balance Volume) accumulation
  - Test A/D Line (Accumulation/Distribution)
  - Test MFI (Money Flow Index) calculations
  - File: `tests/unit/indicator/test_volume_indicators.py`

### 4.2 Complex Indicator Implementation

- [ ] **T028** Implement MACD (Moving Average Convergence Divergence)
  - Create `MACD` class with fast/slow EMA and signal line
  - Calculate MACD line, signal line, and histogram
  - Add configurable periods (12, 26, 9 default)
  - Dependencies: T020 (EMA)
  - File: `hikyuu_pure/indicator/macd.py`

- [ ] **T029** [P] Implement Bollinger Bands (BOLL)
  - Create `BOLL` class with middle, upper, lower bands
  - Use MA and STDEV for band calculation
  - Add bandwidth and %B calculations
  - Dependencies: T019 (MA), T022 (STDEV)
  - File: `hikyuu_pure/indicator/boll.py`

- [ ] **T030** [P] Implement RSI (Relative Strength Index)
  - Create `RSI` class with gain/loss ratio calculation
  - Use EMA for smoothing (Wilder's smoothing)
  - Add overbought/oversold level configuration
  - Dependencies: T020 (EMA)
  - File: `hikyuu_pure/indicator/rsi.py`

- [ ] **T031** [P] Implement KDJ Stochastic Oscillator
  - Create `KDJ` class with %K, %D, %J calculations
  - Implement stochastic %K and smoothed %D
  - Add %J momentum calculation (%J = 3*%K - 2*%D)
  - Dependencies: T019 (MA)
  - File: `hikyuu_pure/indicator/kdj.py`

- [ ] **T032** [P] Implement ATR (Average True Range)
  - Create `ATR` class with true range calculation
  - Use EMA for ATR smoothing
  - Handle gap days and price volatility
  - Dependencies: T020 (EMA)
  - File: `hikyuu_pure/indicator/atr.py`

---

## Phase 5: Integration & Compatibility Layer

### 5.1 Integration Testing

- [ ] **T033** Comprehensive indicator integration tests
  - Test indicator chaining and composition
  - Test multi-timeframe indicator calculations
  - Test indicator parameter optimization scenarios
  - File: `tests/integration/test_indicator_integration.py`

- [ ] **T034** API compatibility validation tests
  - Test existing hikyuu strategy code compatibility
  - Verify function signatures and return types match
  - Test backward compatibility with user strategies
  - File: `tests/integration/test_api_compatibility.py`

- [ ] **T035** Performance regression tests
  - Compare calculation times with C++ implementation
  - Measure memory usage scaling (target: <2GB for 1M records)
  - Test parallel processing capabilities
  - File: `tests/performance/test_performance_regression.py`

### 5.2 Compatibility Implementation

- [ ] **T036** Create legacy API compatibility layer
  - Create `hikyuu_compat` module with original API
  - Implement function wrappers maintaining signatures
  - Add deprecation warnings for changed behavior
  - Dependencies: All core and indicator implementations (T009-T032)
  - File: `hikyuu_compat/legacy_api.py`

- [ ] **T037** [P] Implement data migration utilities
  - Create converters for existing HDF5/MySQL data
  - Add data format validation and error handling
  - Create migration progress tracking
  - Dependencies: T013 (StockManager)
  - File: `hikyuu_pure/utils/migration.py`

---

## Phase 6: Documentation & Examples

- [ ] **T038** [P] Create API documentation
  - Generate docs from docstrings using Sphinx
  - Create usage examples for each indicator
  - Add performance tuning guidelines
  - Files: `docs/api/`, `docs/examples/`, update `README.md`

- [ ] **T039** [P] Create migration guide and examples
  - Write step-by-step migration instructions
  - Create before/after code examples
  - Document breaking changes and workarounds
  - Dependencies: T036 (compatibility layer), T037 (migration utilities)
  - Files: `docs/migration_guide.md`, `examples/migration/`

- [ ] **T040** [P] Update installation and deployment docs
  - Update `setup.py` with pure Python dependencies
  - Create pip/conda installation instructions
  - Add troubleshooting guide
  - Files: `docs/installation.md`, update `setup.py`

---

## Dependencies & Execution Order

### Critical Path (Sequential Dependencies)
```
T001-T003 (Setup)
  ↓
T004-T008 (Core Tests)
  ↓
T009 (Datetime) → T010 (KRecord) → T011 (KData) → T012-T013 (Stock/Manager)
  ↓
T014-T017 (Indicator Tests)
  ↓
T018 (IndicatorBase) → T019-T024 (Basic Indicators)
  ↓
T025-T027 (Complex Tests)
  ↓
T028-T032 (Complex Indicators)
  ↓
T033-T035 (Integration Tests) → T036-T037 (Compatibility)
  ↓
T038-T040 (Documentation)
```

### Parallel Execution Opportunities
- **Setup Phase**: T002, T003 can run in parallel after T001
- **Core Tests**: T004-T008 can all run in parallel (different files)
- **Core Implementation**: T012, T013 can run in parallel after T011
- **Basic Indicator Tests**: T014-T017 can run in parallel
- **Basic Indicators**: T019-T024 can run in parallel after T018
- **Complex Indicator Tests**: T025-T027 can run in parallel
- **Complex Indicators**: T029-T032 can run in parallel (T028 needs EMA)
- **Documentation**: T038-T040 can run in parallel

### Parallel Example Commands
```bash
# Launch basic indicator implementations together:
Task: "Implement Simple Moving Average (MA) in hikyuu_pure/indicator/ma.py"
Task: "Implement Exponential Moving Average (EMA) in hikyuu_pure/indicator/ema.py"
Task: "Implement Weighted Moving Average (WMA) in hikyuu_pure/indicator/wma.py"
Task: "Implement Standard Deviation (STDEV) in hikyuu_pure/indicator/stdev.py"
```

## Validation Checkpoints

### Phase 1 Success (T001-T003)
- [x] Clean Python package structure created
- [x] Development environment configured
- [x] Code quality tools operational

### Phase 2 Success (T004-T013)
- [ ] All core data structure tests written and failing
- [ ] KRecord, KData, Stock classes implemented and tested
- [ ] Memory usage < 2GB for 1M records
- [ ] Basic operations perform acceptably

### Phase 3 Success (T014-T024)
- [ ] Basic indicator tests written and failing
- [ ] All basic indicators implemented with <1e-10 precision
- [ ] Performance target <10ms for 100K points achieved
- [ ] 20+ core indicators migrated successfully

### Phase 4 Success (T025-T032)
- [ ] Complex indicator tests comprehensive
- [ ] MACD, RSI, KDJ, ATR implemented correctly
- [ ] Advanced indicators perform within targets
- [ ] Parameter optimization supported

### Phase 5 Success (T033-T037)
- [ ] Integration tests demonstrate end-to-end functionality
- [ ] API compatibility maintained for existing code
- [ ] Performance regression tests pass
- [ ] Migration utilities handle existing data

### Phase 6 Success (T038-T040)
- [ ] Complete API documentation available
- [ ] Migration guide enables smooth transitions
- [ ] Installation process works cross-platform

## Constitutional Compliance

### Code Quality Standards ✓
- Type hints required for all public APIs
- Comprehensive docstrings following Google style
- Code coverage >90% for critical paths

### Testing-First Development ✓
- All tests written before implementation (T004-T008, T014-T017, T025-T027)
- Tests must fail before implementation begins
- Unit, integration, and performance tests included

### Performance Excellence ✓
- Specific targets: <10ms indicators, <1s portfolio, <100ms data retrieval
- Memory usage targets: <2GB for 1M records
- Performance regression tests included

### Observability ✓
- Structured logging in all components
- Performance metrics collection
- Error tracking with context

This task breakdown provides 40 specific, actionable tasks that can be executed following TDD principles and constitutional requirements, with clear dependencies and parallel execution opportunities.
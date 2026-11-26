# Architecture Decisions

## ADR-001: Current QGIS Test Environment

- Status: Accepted
- Date: 2026-11-26

### Context

The plugin is being prepared for Qt 6 and QGIS 4, while QGIS 3.44.11 is available locally for testing.

### Decision

For now, run plugin tests against the local QGIS 3.44.11 installation. KADAS Albireo is also assumed to be available locally, but does not replace the chosen QGIS test environment.

### Consequences

- Results from QGIS 3.44 do not establish compatibility with QGIS 4 or Qt 6.
- Compatibility claims for other environments require separate verification.

## ADR-002: Theme-Aware Panel Identity

- Status: Accepted
- Date: 2026-11-26

### Context

APP-6(D) needs a recognizable identity while remaining legible in QGIS light and dark themes.

### Decision

Use a shared, compact panel header with a teal accent and QGIS theme icons. Keep native widget palettes and provide text fallbacks when icons are unavailable.

### Consequences

- The plugin does not override the host application's global colors or style.
- Appearance and icon availability must be checked on supported QGIS versions and themes.
---
type: concept
status: done
created: 2026-04-11
updated: 2026-12-23
up:
  - "[[Matriz App - Indice]]"
tags:
  - matriz-app
  - archivo
---

# Análisis detallado de mejoras de alto impacto

---


## 1. Eliminar `transition: all`

### Ubicaciones actuales

| Archivo | Selector / contexto | Propiedades que realmente cambian |
|---------|---------------------|-----------------------------------|
| `BenchDetail.css` | `.edit-input` | `border-color`, `box-shadow` (en :hover/:focus) |
| `EntityDetail.styles.css` | `.entity-value[data-editing='true']` | `padding`, `border`, `background`, `border-radius` |
| `ExpandableCard.js` | `style` en `Card` | Padding/height del body (controlado por `styles.body`) |
| `Home.js` | `cardStyle` | `box-shadow`, `background` (según `appearance`) |
| `ToggleGroup.js` | botón | Probablemente `opacity`, `transform` en hover |
| `BenchesWorldMap.js` | países y leyenda | `fill`, `opacity` en hover |
| `themes.css` | `body, #root, .ant-layout` | `transition: all 0s` → transición desactivada (correcto) |

### Por qué duele `transition: all`

El navegador debe comprobar cambios en todas las propiedades animables en cada frame. Con `transition: all` se hace trabajo innecesario y se aumenta el coste en árboles grandes (tablas, mapas, cards).

### Reemplazos recomendados

```css
/* BenchDetail.css - .edit-input */
/* Antes: transition: all 0.3s !important; */
transition: border-color 0.3s ease, box-shadow 0.3s ease !important;
```

```css
/* EntityDetail.styles.css - .entity-value[data-editing='true'] */
/* Antes: transition: all 0.3s; */
transition: padding 0.25s ease, border-color 0.25s ease, background 0.25s ease, border-radius 0.25s ease;
```

Para Home cards, ToggleGroup y BenchesWorldMap: definir solo las propiedades que cambian (p. ej. `box-shadow`, `background`, `opacity`, `fill`).

### Impacto estimado

- Mayor en `BenchesWorldMap` (muchos `<path>` con `transition`) y en `EntityDetail` (muchas filas con hover).
- Menor en inputs y cards.
- Riesgo bajo si se sustituye bien; conviene revisar cada caso en hover/focus.

---

## 2. Lazy loading de rutas con `React.lazy`

### Estado actual

En `App.js` hay imports síncronos de 18+ páginas. Al navegar, el módulo de la ruta destino ya está en memoria, pero Vite genera un único bundle o chunks definidos manualmente (`manualChunks` en vite.config). Las páginas no generan chunks por ruta.

### Posible implementación

```javascript
// App.js - ejemplo
const Dashboard = React.lazy(() => import('./pages/Dashboard'));
const BenchDetail = React.lazy(() => import('./pages/BenchDetail'));
// ... etc

// En AppRoutes, envolver cada ruta:
<Suspense fallback={<PageSkeleton />}>
  <Routes>
    <Route path="dashboard" element={<Dashboard />} />
    ...
  </Routes>
</Suspense>
```

### Detalles importantes

**PrivateRoute y Suspense**

`PrivateRoute` devuelve `children` o `<Navigate>`. Con `React.lazy`, el hijo puede estar en estado de carga. Flujo típico:

1. `PrivateRoute` pasa → renderiza `<Layout><Outlet /></Layout>`
2. `Outlet` resuelve la ruta → por ejemplo `<BenchDetail />`
3. `BenchDetail` es lazy → Suspense muestra el fallback hasta que carga

El fallback debe ir dentro del árbol donde está el lazy. Opción recomendada: un único `<Suspense>` que envuelva el contenido de Layout (por ejemplo alrededor de donde se usa `Outlet`), con un skeleton ligero, no `LoadingOverlay` fullscreen.

**Prefetch y lazy**

`prefetchForRoute` hoy precarga datos, no JS. Con `React.lazy`, los chunks se cargan al montar el componente. Para mejorar:

- Opción 1: `prefetchForRoute` también precargue el chunk: `import('./pages/Dashboard')` al hacer hover.
- Opción 2: `modulepreload` o `<link rel="modulepreload">` en el `<head>` (requiere conocer el hash del chunk en build).

La opción 1 es viable: al hacer hover, además de fetchear datos, se fuerza la descarga del chunk con `import()`, de forma que al clicar la ruta el chunk ya está en caché.

**Orden de Suspense**

Estructura sugerida:

```
Router
  PrivateRoute (auth)
    Layout
      Suspense fallback={<PageSkeleton />}
        Routes
          Route path="dashboard" element={<Dashboard />}  // lazy
          ...
```

Así el fallback solo aparece en rutas privadas y mientras carga el componente de la página.

**Páginas candidatas a lazy**

Prioridad alta (más pesadas):

- `Dashboard` (KPIs, charts, mapa)
- `EntityAnalyticsPage`
- `BenchDetail`, `TestDetail`, `DeviceDetail` (EntityDetail)
- `StatusPage`, `TimelinePage`

Mantener síncronas:

- `Home`, `LoginPage`
- Rutas muy ligeras o que se visitan de inmediato tras login

### Impacto y riesgos

- Menos JS inicial: chunks de páginas se cargan solo al navegar.
- Posible retraso al cambiar de ruta hasta que termina la carga del chunk.
- Con prefetch en hover, el impacto en tiempo percibido es bajo.
- Riesgo: asegurarse de que no haya exports nombrados usados de forma dinámica de forma incorrecta; las páginas por defecto son `export default`.

---

## 3. Desactivar animaciones secundarias durante la transición

### Puntos de animación secundaria

1. **`meta-content`** (EntityDetail): `animation: meta-fade-slide 160ms` cada vez que cambia `selectedGroup` (línea 728 de EntityDetail.js; el `key` fuerza remount).
2. **Charts** (DistributionChart y similares): `animation: true` en `@ant-design/plots`.

### Relación con la transición de página

- Navegación list → detail: la transición de página dura 860 ms; EntityDetail monta y dispara meta-fade-slide casi de inmediato.
- Navegación level 1 → level 1 (p. ej. Home → Dashboard): 560 ms; Dashboard monta gráficos con animaciones activas.
- En ambos casos, animaciones secundarias compiten por CPU/GPU con la animación principal.

### Enfoque con `TransitionDirectionContext`

`Layout` ya expone `TransitionDirectionContext` con `direction`, `useVerticalAxis`, `isNavHovered`. Se puede extender para indicar que la transición está en curso, por ejemplo:

- `isTransitioning: boolean` que sea `true` durante la transición de entrada (o hasta `onExitComplete`).
- O `transitionPhase: 'idle' | 'entering' | 'exiting'`.

Las páginas pueden consumir este valor y, si `isTransitioning` o `transitionPhase !== 'idle'`, desactivar animaciones decorativas.

**Para meta-fade-slide**

Solo se puede desactivar con CSS. Opciones:

- Añadir una clase al `body` o a un contenedor cuando `isTransitioning` es true, p. ej. `.no-secondary-animations .meta-content { animation: none }`.
- O aplicar la clase directamente en el contenedor de EntityDetail cuando detecte transición activa.

**Para charts**

DistributionChart recibe `animation` en su config. Si recibe un prop `disableAnimations` (o similar desde un hook que use el contexto), puede usar `animation: !disableAnimations`.

**Detectar fin de transición**

PageTransition no expone un callback de “animación completada”. AnimatePresence tiene `onExitComplete`, pero la entrada puede terminar antes. Opciones:

- Exponer algo como `onEnterComplete` en PageTransition y propagarlo vía contexto.
- O usar un timeout: considerar “transición activa” durante `ANIM_DURATION_DETAIL_MS` (860 ms) tras el cambio de ruta.

### Impacto estimado

- Reducción de trabajo de animación durante la transición (160 ms de meta-fade + animaciones de charts).
- Menor competencia con la animación de página.
- Riesgo: si el timeout o la duración no coinciden con la animación real, puede haber desincronización; conviene derivar el estado de la transición cuando sea posible.

---

## 4. Evitar `max-height` en Collapse

### Implementación actual

`EntityDetail.styles.css` (aprox. líneas 306–319):

```css
.feature-group-collapse .ant-collapse-content-box {
  max-height: 0;
  opacity: 0;
  overflow: hidden;
  transition: max-height 0.32s cubic-bezier(0.215, 0.61, 0.355, 1), opacity 0.32s linear;
}

.feature-group-collapse .ant-collapse-item > .ant-collapse-content.ant-collapse-content-active .ant-collapse-content-box {
  max-height: 9999px;
  opacity: 1;
}
```

### Problema con `max-height`

La transición de `max-height` provoca layout en cada frame: el navegador calcula altura, reflow, repaint. Con varios grupos expandibles, el coste se multiplica.

### Alternativas

**A) CSS Grid (grid-template-rows)**

```css
.collapse-content {
  display: grid;
  grid-template-rows: 0fr;
  transition: grid-template-rows 0.32s ease;
}
.collapse-content.open {
  grid-template-rows: 1fr;
}
.collapse-inner {
  overflow: hidden;
  min-height: 0;
}
```

Aquí la transición es de `0fr` a `1fr`, que suele ser más eficiente que `max-height`. Requiere adaptar el markup (un wrapper con `overflow: hidden`).

**B) `transform: scaleY`**

Se puede animar `transform: scaleY(0)` → `scaleY(1)` con `transform-origin: top`. Evita layout, pero el contenido se escala (puede verse raro con texto e iconos).

**C) Mantener `max-height` con optimizaciones**

- Reducir duración, p. ej. 0.32s → 0.2s.
- Usar un `max-height` concreto en vez de `9999px` (p. ej. `max-height: 500px`) para limitar el rango de interpolación.
- Añadir `contain: layout` si el contenido lo permite.

**D) Sin animación**

La guía de animaciones indica que se deshabilitaron algunas animaciones de Collapse; actualmente están activas otra vez. Volver a `transition: none` es la opción más simple si el problema de rendimiento es claro.

### Impacto y esfuerzo

- Alternativa A: mejor rendimiento, pero más cambios en estructura y estilos.
- Alternativa D: mínimo esfuerzo, impacto inmediato.
- Alternativas B y C: mejoras menores o parciales.

---

## 5. LazyMotion de Framer Motion

### Uso actual

- `Layout.js`: `AnimatePresence`
- `PageTransition.jsx`: `motion`, `useIsPresent`

No se usan gestures (pan, drag), layout animations ni características pesadas. `domAnimation` debería cubrir lo necesario.

### Migración a LazyMotion

En framer-motion v11, la API puede diferir del nuevo “motion” (v12+). Comprobar imports en la documentación de v11.

Ejemplo genérico:

```javascript
// En App.js o Layout wrapper
import { LazyMotion, domAnimation } from 'framer-motion';
// o en v12: from 'motion/react'

<LazyMotion features={domAnimation} strict>
  <App />
</LazyMotion>
```

PageTransition debe usar `m` en lugar de `motion`:

```javascript
import { m, useIsPresent } from 'framer-motion';
// ...
<m.div ...>
```

Con `strict`, si algún componente sigue usando `motion` dentro de `LazyMotion`, fallará en desarrollo y habrá que migrarlo a `m`.

### Impacto en bundle

- Bundle inicial más pequeño (~4.6 KB de core).
- `domAnimation` se carga de forma síncrona al montar la app.
- El ahorro total depende de qué se quite del bundle principal; puede ser del orden de 10–25 KB (gzipped).

### Verificaciones

1. Buscar usos de `motion` y `AnimatePresence` en el repo y asegurarse de que `AnimatePresence` siga disponible con `domAnimation`.
2. Confirmar en la documentación de framer-motion v11 la existencia y el API de `LazyMotion` y `m`.
3. Probar en dev y prod que las transiciones funcionen igual.

---

## Priorización sugerida

| Mejora                     | Impacto | Esfuerzo | Riesgo |
|---------------------------|---------|----------|--------|
| `transition: all` → explícito | Medio   | Bajo     | Bajo   |
| LazyMotion                | Medio (bundle) | Medio  | Medio  |
| Animaciones secundarias   | Medio   | Medio    | Bajo   |
| React.lazy rutas          | Alto    | Alto     | Medio  |
| Collapse sin `max-height` | Medio   | Medio–alto | Medio |

Orden recomendado: primero `transition: all`, luego LazyMotion y animaciones secundarias, después React.lazy si el bundle inicial sigue siendo un problema, y por último el Collapse si se confirma que afecta al rendimiento.

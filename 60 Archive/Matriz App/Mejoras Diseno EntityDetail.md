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

# Mejoras de diseño para EntityDetail

Veo varios puntos de mejora en el diseño actual. Voy a proponer diferentes soluciones independientes que puedes implementar paso a paso:

## Paso 1: Mejorar la distribución de las tarjetas

```jsx
// Modifica la propiedad Col para que las tarjetas se distribuyan mejor (línea ~670)
<Col 
  xs={24} 
  sm={24} 
  md={expandedGroups.includes(featureType.name) ? 24 : 12} 
  lg={expandedGroups.includes(featureType.name) ? 12 : 8} 
  xl={expandedGroups.includes(featureType.name) ? 8 : 6} 
  key={featureType.id || featureType.name}
  style={{ 
    marginBottom: 16,
    transition: 'all 0.3s ease'
  }}
>
```

Esta mejora hace que los grupos expandidos ocupen más espacio que los colapsados, lo que permite mostrar mejor su contenido y aprovecha el espacio disponible.

## Paso 2: Añadir altura mínima a las tarjetas colapsadas

```jsx
// Modifica el estilo de la Card (línea ~690)
style={{
  boxShadow: `0 1px 2px ${token.colorBgElevated}`,
  minHeight: expandedGroups.includes(featureType.name) ? 'auto' : '60px',
  display: 'flex',
  flexDirection: 'column'
}}
```

Esto asegura que las tarjetas colapsadas tengan una altura uniforme, mejorando la estética general.

## Paso 3: Mejorar la estética de los títulos de los grupos

```jsx
// Modifica el estilo del título (línea ~682)
<span style={{
  fontSize: '16px',
  fontWeight: 600,
  letterSpacing: '0.5px',
  textTransform: 'uppercase',
  color: token.colorTextHeading,
  padding: '4px 0',
  borderBottom: expandedGroups.includes(featureType.name) ? 
    `2px solid ${token.colorPrimary}` : 'none'
}}>
  {featureType.name}
</span>
```

Este cambio añade una línea decorativa debajo del título cuando el grupo está expandido, mejorando la indicación visual.

## Paso 4: Organizar las tarjetas en una cuadrícula más dinámica (Masonry Layout)

```jsx
// Añade estas propiedades al Row que contiene las tarjetas (línea ~660)
<Row 
  gutter={[16, 16]} 
  style={{ 
    marginTop: 24,
    display: 'flex',
    flexWrap: 'wrap',
    alignItems: 'flex-start'
  }}
>
```

Esto crea un layout tipo "masonry" que distribuye mejor los elementos según su altura.

## Paso 5: Añadir animaciones suaves para mejorar la experiencia de usuario

```jsx
// Modifica el estilo bodyStyle de Card (línea ~710)
bodyStyle={{ 
  padding: 0,
  opacity: expandedGroups.includes(featureType.name) ? 1 : 0,
  maxHeight: expandedGroups.includes(featureType.name) ? '1000px' : '0px',
  overflow: 'hidden',
  transition: 'all 0.3s cubic-bezier(0.645, 0.045, 0.355, 1)'
}}
```

Esto añade una transición más suave al expandir/colapsar los grupos.

## Paso 6: Mejorar la visualización de las tablas internas

```jsx
// Modifica la configuración de la Table (línea ~730)
<Table
  size="small"
  pagination={false}
  showHeader={false}
  bordered
  tableLayout="fixed"
  scroll={{ x: 'max-content' }}
  // ... Resto del código
/>
```

Esto asegura que las tablas manejen mejor el contenido largo y tengan un diseño consistente.

## Paso 7: Añadir conteo de características a los títulos de los grupos

```jsx
// Modifica el título para mostrar el número de características (línea ~682)
<span style={{ /* ... estilos existentes ... */ }}>
  {featureType.name} 
  <small style={{ 
    marginLeft: 8, 
    opacity: 0.7, 
    fontWeight: 'normal', 
    fontSize: '12px' 
  }}>
    ({featureType.features.length})
  </small>
</span>
```

Esto proporciona información adicional útil sobre cuántas características contiene cada grupo.

Puedes implementar cada paso independientemente y evaluar cómo mejora el diseño. Estas soluciones son compatibles tanto con el modo oscuro como con el modo claro.

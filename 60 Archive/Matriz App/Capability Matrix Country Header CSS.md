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

# Capability Matrix Country Header Css

sticky header 

Tienes razón, necesito pensar esto mejor. El problema no es hacer sticky todo el header, sino **reposicionar solo el texto del país dentro de su propia celda** según lo que se ve.

## **Solución CSS pura: Transform dentro de la celda**

```css:frontend/src/styles/CapabilityMatrix.css
/* Solo reposicionar el texto DENTRO de su celda, no la celda completa */
.country-header {
  position: relative;
  transition: transform 0.1s ease-out;
}

/* Cuando hay scroll horizontal, el texto se mueve dentro de su espacio */
.ant-table-container:has(.ant-table-body[scrollLeft]) .country-header {
  transform: translateX(var(--country-offset, 0px));
}
```

Pero esto requiere JavaScript para calcular `--country-offset`...

## **Mejor solución: CSS Scroll-driven Animations (Experimental)**

```css:frontend/src/styles/CapabilityMatrix.css
/* Experimental - Solo Chrome/Firefox recientes */
@supports (animation-timeline: scroll()) {
  .country-header {
    animation: country-center linear;
    animation-timeline: scroll(horizontal nearest);
  }
  
  @keyframes country-center {
    from { transform: translateX(0); }
    to { transform: translateX(calc(50vw - 50%)); }
  }
}
```

## **Solución realista: CSS Grid con sticky positioning**

```css:frontend/src/styles/CapabilityMatrix.css
/* Hacer que el texto del país "flote" dentro de su grupo */
.ant-table-thead th[colspan] {
  position: relative;
  overflow: visible;
}

.country-header {
  position: sticky;
  left: 50%; /* Se mantiene en el centro de lo visible */
  transform: translateX(-50%);
  z-index: 1;
  background: var(--ant-color-bg-container);
  padding: 4px 8px;
  border-radius: 4px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  width: max-content;
}
```

**¿Esta última opción te parece mejor?** Solo afecta al texto del país, no a toda la estructura de la tabla.

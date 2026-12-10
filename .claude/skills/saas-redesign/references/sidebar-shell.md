# Sidebar shell pattern

Adapt this into the app's root component, usually `App.vue`. Keep the app's existing component names, i18n calls (`t('nav.x')`), links and modals. This file shows the structure, not code to paste blindly. Match the root component's existing API style: Options API with `setup()`, or `<script setup>`.

## Template

```vue
<template>
  <div class="app-shell" :class="{ 'nav-open': navOpen }">
    <aside id="app-sidebar" class="sidebar">
      <div class="sidebar-brand">
        <span class="brand-name"><!-- existing company name --></span>
        <span class="brand-sub"><!-- existing subtitle, if any --></span>
      </div>

      <nav class="sidebar-nav" aria-label="Main">
        <!-- One router-link per existing top-nav link; same `to` and label.
             router-link sets aria-current="page" on the exact-active link. -->
        <router-link v-for="item in navItems" :key="item.to" :to="item.to"
                     class="nav-item" @click="navOpen = false">
          {{ t(item.label) }}
        </router-link>
      </nav>

      <div class="sidebar-footer">
        <!-- Moved from the old top nav: language switcher, profile menu, etc. -->
      </div>
    </aside>

    <div class="sidebar-backdrop" @click="navOpen = false"></div>

    <div class="app-main">
      <header class="topbar">
        <button class="menu-button" type="button" aria-controls="app-sidebar"
                :aria-expanded="navOpen" @click="navOpen = !navOpen">
          <span class="visually-hidden">Toggle navigation</span>
          <span class="menu-icon" aria-hidden="true"></span>
        </button>
        <!-- Optional: global filters, search or actions that used to sit in the top nav -->
      </header>

      <main class="main-content">
        <router-view />
      </main>
    </div>
  </div>
</template>
```

`navItems` is a plain array, for example `[{ to: '/', label: 'nav.overview' }, ...]`, built from the old links in the same order.

**Active state for `/`**: `router-link-active` matches `/` on every route. Style `.router-link-exact-active` for the root item, or keep the app's existing `$route.path === '/'` check.

## Script additions

```js
import { ref, watch, onMounted, onBeforeUnmount } from 'vue'
import { useRoute } from 'vue-router'

const navOpen = ref(false)
const route = useRoute()
// Close the mobile drawer whenever the route changes, including back/forward navigation
watch(() => route.fullPath, () => { navOpen.value = false })
const onKey = (e) => { if (e.key === 'Escape') navOpen.value = false }
onMounted(() => document.addEventListener('keydown', onKey))
onBeforeUnmount(() => document.removeEventListener('keydown', onKey))
```

## CSS (global, uses tokens)

```css
body { margin: 0; background: var(--color-bg); color: var(--color-text);
       font: var(--text-base)/1.5 var(--font-sans); }

.app-shell { min-height: 100vh; }

.sidebar {
  position: fixed; inset: 0 auto 0 0; width: var(--sidebar-width);
  display: flex; flex-direction: column; gap: var(--space-6);
  padding: var(--space-6) var(--space-4);
  background: var(--sidebar-bg); color: var(--sidebar-text);
  overflow-y: auto; z-index: 40;
}
.sidebar-brand { display: flex; flex-direction: column; padding: 0 var(--space-2); }
.brand-name { color: var(--sidebar-text-active); font-weight: 600; font-size: var(--text-md); }
.brand-sub { font-size: var(--text-xs); color: var(--sidebar-text); }

.sidebar-nav { display: flex; flex-direction: column; gap: var(--space-1); flex: 1; }
.nav-item {
  display: flex; align-items: center; gap: var(--space-3);
  padding: var(--space-2) var(--space-3); border-radius: var(--radius-sm);
  color: var(--sidebar-text); text-decoration: none; font-weight: 500;
  transition: background var(--transition), color var(--transition);
}
.nav-item:hover { background: var(--sidebar-item-hover); color: var(--sidebar-text-active); }
.nav-item.router-link-exact-active,
.nav-item[aria-current="page"] { background: var(--sidebar-item-active); color: var(--sidebar-text-active); }
.nav-item:focus-visible, .menu-button:focus-visible {
  outline: 2px solid var(--color-accent); outline-offset: 2px;
}

.sidebar-footer { border-top: 1px solid rgba(255,255,255,0.08); padding-top: var(--space-4);
                  display: flex; flex-direction: column; gap: var(--space-3); }

.app-main { margin-left: var(--sidebar-width); min-height: 100vh; display: flex; flex-direction: column; }
.topbar {
  position: sticky; top: 0; z-index: 30; display: flex; align-items: center; gap: var(--space-4);
  min-height: 56px; padding: 0 var(--space-6);
  background: var(--color-surface); border-bottom: 1px solid var(--color-border);
}
.main-content { width: 100%; max-width: 1400px; padding: var(--space-6); box-sizing: border-box; }

.menu-button { display: none; background: none; border: 1px solid var(--color-border);
               border-radius: var(--radius-sm); padding: var(--space-2); cursor: pointer; }
.menu-icon, .menu-icon::before, .menu-icon::after {
  display: block; width: 18px; height: 2px; background: var(--color-text); position: relative; content: "";
}
.menu-icon::before { position: absolute; top: -6px; }
.menu-icon::after { position: absolute; top: 6px; }
.sidebar-backdrop { display: none; }

.visually-hidden { position: absolute; width: 1px; height: 1px; overflow: hidden;
                   clip: rect(0 0 0 0); white-space: nowrap; }

@media (max-width: 1023px) {
  .sidebar { transform: translateX(-100%); transition: transform var(--transition); box-shadow: var(--shadow-md); }
  .nav-open .sidebar { transform: none; }
  .nav-open .sidebar-backdrop { display: block; position: fixed; inset: 0; background: rgba(15,23,42,0.4); z-index: 35; }
  .app-main { margin-left: 0; }
  .menu-button { display: inline-flex; }
  .main-content { padding: var(--space-4); }
}
```

## Shared component styles (restyle once, every view benefits)

```css
.page-header { margin-bottom: var(--space-6); }
.page-header h2 { margin: 0; font-size: var(--text-xl); font-weight: 600; }
.page-header p { margin: var(--space-1) 0 0; color: var(--color-text-muted); }

.stats-grid { display: grid; gap: var(--space-4); margin-bottom: var(--space-6);
              grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); }
.stat-card, .card { background: var(--color-surface); border: 1px solid var(--color-border);
                    border-radius: var(--radius-md); box-shadow: var(--shadow-sm); }
.stat-card { padding: var(--space-5); }
.stat-label { font-size: var(--text-sm); color: var(--color-text-muted); }
.stat-value { font-size: var(--text-2xl); font-weight: 600; font-variant-numeric: tabular-nums; }
.card { padding: var(--space-5) var(--space-6); margin-bottom: var(--space-6); }
.card-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: var(--space-4); }
.card-title { margin: 0; font-size: var(--text-md); font-weight: 600; }

table { width: 100%; border-collapse: collapse; font-variant-numeric: tabular-nums; }
th { text-align: left; font-size: var(--text-xs); font-weight: 600; text-transform: uppercase;
     letter-spacing: .04em; color: var(--color-text-muted); padding: var(--space-3) var(--space-4);
     border-bottom: 1px solid var(--color-border); }
td { padding: var(--space-3) var(--space-4); border-bottom: 1px solid var(--color-border); }
tbody tr:hover { background: var(--color-bg); }

.btn-primary { background: var(--color-accent); color: #fff; border: 0; border-radius: var(--radius-sm);
               padding: var(--space-2) var(--space-4); font-weight: 500; cursor: pointer;
               transition: background var(--transition); }
.btn-primary:hover { background: var(--color-accent-hover); }
.btn-primary:disabled { opacity: .5; cursor: not-allowed; }
```

<template>
  <div class="app">
    <header class="top-nav">
      <div class="nav-container">
        <div class="logo">
          <h1>Northwind Ops</h1>
          <span class="subtitle">Logistics Console</span>
        </div>
        <nav class="nav-tabs">
          <router-link to="/" :class="{ active: $route.path === '/' }">Overview</router-link>
          <router-link to="/shipments" :class="{ active: $route.path === '/shipments' }">Shipments</router-link>
          <router-link to="/settings" :class="{ active: $route.path === '/settings' }">Settings</router-link>
        </nav>
        <select class="lang" v-model="lang" aria-label="Language">
          <option value="en">EN</option>
          <option value="fr">FR</option>
        </select>
      </div>
    </header>
    <main class="main-content">
      <router-view />
    </main>
  </div>
</template>

<script>
import { ref } from 'vue'
export default {
  name: 'App',
  setup() {
    const lang = ref('en')
    return { lang }
  }
}
</script>

<style>
body { margin: 0; font-family: Arial, sans-serif; background: #f5f5f5; color: #222; }
.top-nav { background: #fff; border-bottom: 1px solid #ddd; }
.nav-container { display: flex; align-items: center; justify-content: space-between; padding: 10px 30px; }
.logo h1 { margin: 0; font-size: 20px; }
.subtitle { font-size: 11px; color: #888; }
.nav-tabs a { margin: 0 14px; color: #555; text-decoration: none; padding: 18px 0; }
.nav-tabs a.active { color: #1a73e8; border-bottom: 3px solid #1a73e8; }
.lang { padding: 3px; }
.main-content { padding: 25px 40px; }
.page-header h2 { margin: 0 0 6px; font-size: 26px; }
.page-header p { color: #777; margin: 0 0 18px; }
.stats-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 15px; margin-bottom: 22px; }
.stat-card { background: #fff; padding: 18px; border-radius: 4px; box-shadow: 0 2px 6px rgba(0,0,0,0.15); }
.stat-label { color: #999; font-size: 12px; }
.stat-value { font-size: 30px; font-weight: bold; }
.card { background: #fff; padding: 14px 22px; border-radius: 10px; box-shadow: 0 3px 10px rgba(0,0,0,0.2); }
table { width: 100%; border-collapse: collapse; }
th, td { padding: 9px 7px; border-bottom: 1px solid #eee; text-align: left; }
</style>

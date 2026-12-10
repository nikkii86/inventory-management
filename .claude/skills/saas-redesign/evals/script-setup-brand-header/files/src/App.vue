<script setup>
import { ref } from 'vue'
const query = ref('')
const menuOpen = ref(false)
</script>

<template>
  <header class="header">
    <div class="brand">Bloom<span>CRM</span></div>
    <nav>
      <RouterLink to="/contacts">Contacts</RouterLink>
      <RouterLink to="/deals">Deals</RouterLink>
      <RouterLink to="/reports">Reports</RouterLink>
    </nav>
    <input v-model="query" class="search" placeholder="Search..." aria-label="Search" />
    <div class="user">
      <button @click="menuOpen = !menuOpen" :aria-expanded="menuOpen">AK</button>
      <ul v-if="menuOpen" class="user-menu">
        <li>Profile</li>
        <li>Sign out</li>
      </ul>
    </div>
  </header>
  <RouterView :query="query" />
</template>

<style scoped>
.header { display: flex; align-items: center; gap: 22px; padding: 12px 28px; background: #6d28d9; color: white; }
.brand { font-weight: 800; font-size: 21px; }
.brand span { font-weight: 300; margin-left: 3px; }
nav a { color: #e9d5ff; margin-right: 18px; text-decoration: none; }
nav a.router-link-active { color: white; text-decoration: underline; }
.search { margin-left: auto; padding: 7px 11px; border-radius: 20px; border: none; width: 220px; }
.user { position: relative; }
.user button { border-radius: 50%; width: 34px; height: 34px; border: 2px solid white; background: #5b21b6; color: white; }
.user-menu { position: absolute; right: 0; top: 40px; background: white; color: #333; list-style: none; padding: 8px 0; margin: 0; box-shadow: 0 4px 14px rgba(0,0,0,.25); width: 140px; }
.user-menu li { padding: 6px 14px; }
</style>

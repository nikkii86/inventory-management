import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'
import Dashboard from './views/Dashboard.vue'
import Shipments from './views/Shipments.vue'
import Settings from './views/Settings.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: Dashboard },
    { path: '/shipments', component: Shipments },
    { path: '/settings', component: Settings }
  ]
})

createApp(App).use(router).mount('#app')

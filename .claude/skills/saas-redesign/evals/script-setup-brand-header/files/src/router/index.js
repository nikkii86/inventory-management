import { createRouter, createWebHistory } from 'vue-router'
import Contacts from '../views/Contacts.vue'
import Deals from '../views/Deals.vue'
import Reports from '../views/Reports.vue'

export default createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', redirect: '/contacts' },
    { path: '/contacts', component: Contacts },
    { path: '/deals', component: Deals },
    { path: '/reports', component: Reports }
  ]
})

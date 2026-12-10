<script setup>
import { computed } from 'vue'
const props = defineProps({ query: String })
const contacts = [
  { id: 1, name: 'Ana Ruiz', company: 'Helio', email: 'ana@example.com' },
  { id: 2, name: 'Ben Okafor', company: 'Tidewater', email: 'ben@example.com' },
  { id: 3, name: 'Chen Wei', company: 'Lumen', email: 'chen@example.com' }
]
const filtered = computed(() => contacts.filter(c => c.name.toLowerCase().includes((props.query || '').toLowerCase())))
</script>
<template>
  <h1>Contacts</h1>
  <div class="panel">
    <button class="btn">Add contact</button>
    <table style="width:100%;margin-top:14px">
      <tr><th align="left">Name</th><th align="left">Company</th><th align="left">Email</th></tr>
      <tr v-for="c in filtered" :key="c.id"><td>{{ c.name }}</td><td>{{ c.company }}</td><td>{{ c.email }}</td></tr>
    </table>
  </div>
</template>

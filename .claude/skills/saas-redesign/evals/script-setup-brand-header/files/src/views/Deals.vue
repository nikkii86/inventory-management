<script setup>
const stages = [
  { name: 'Lead', count: 12, value: 48000 },
  { name: 'Proposal', count: 5, value: 61000 },
  { name: 'Won', count: 3, value: 39000 }
]
</script>
<template>
  <h1>Deals</h1>
  <div style="display:flex;gap:12px;margin:0 30px">
    <div v-for="s in stages" :key="s.name" class="panel" style="flex:1;margin:0;padding:22px">
      <div style="color:#6b7280;font-size:13px">{{ s.name }}</div>
      <div style="font-size:26px;font-weight:700">{{ s.count }}</div>
      <div style="color:#6d28d9">${{ s.value.toLocaleString() }}</div>
    </div>
  </div>
</template>

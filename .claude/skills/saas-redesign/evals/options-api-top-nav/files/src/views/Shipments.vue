<template>
  <div>
    <div class="page-header"><h2>Shipments</h2><p>Recent shipments</p></div>
    <div class="card">
      <table>
        <thead><tr><th>ID</th><th>Destination</th><th>Status</th></tr></thead>
        <tbody>
          <tr v-for="s in shipments" :key="s.id"><td>{{ s.id }}</td><td>{{ s.dest }}</td><td><span class="badge">{{ s.status }}</span></td></tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
<script>
export default {
  name: 'Shipments',
  data() { return { shipments: [
    { id: 'SH-101', dest: 'Lyon', status: 'In transit' },
    { id: 'SH-102', dest: 'Berlin', status: 'Delayed' },
    { id: 'SH-103', dest: 'Madrid', status: 'Delivered' }
  ] } }
}
</script>
<style scoped>
.badge { background: #e8f0fe; color: #1a73e8; padding: 2px 9px; border-radius: 12px; font-size: 11px; }
</style>

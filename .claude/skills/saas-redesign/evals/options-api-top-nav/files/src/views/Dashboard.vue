<template>
  <div>
    <div class="page-header"><h2>Overview</h2><p>Today at a glance</p></div>
    <div class="stats-grid">
      <div class="stat-card"><div class="stat-label">In transit</div><div class="stat-value">128</div></div>
      <div class="stat-card"><div class="stat-label">Delayed</div><div class="stat-value" style="color:#d93025">7</div></div>
      <div class="stat-card"><div class="stat-label">Delivered</div><div class="stat-value" style="color:#188038">342</div></div>
    </div>
    <div class="card"><h3 style="margin-top:4px">Notes</h3><p>All lanes operating normally.</p></div>
  </div>
</template>
<script>
export default { name: 'Dashboard' }
</script>

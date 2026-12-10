<template>
  <div>
    <div class="page-header"><h2>Settings</h2><p>Workspace preferences</p></div>
    <div class="card">
      <label for="tz">Time zone</label>
      <input id="tz" value="Europe/Paris" style="margin-left:10px;padding:5px" />
      <button style="margin-left:12px;padding:6px 14px;background:#1a73e8;color:#fff;border:none">Save</button>
    </div>
  </div>
</template>
<script>
export default { name: 'Settings' }
</script>

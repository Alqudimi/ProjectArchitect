<template>
  <div class="{{component_name|lower}}-page">
    <div class="container">
      <h1>صفحة {{component_name|title}}</h1>
      <div class="card">
        <p>مرحباً بك في صفحة {{component_name|title}}.</p>
        <p>يمكنك تخصيص هذه الصفحة حسب احتياجاتك.</p>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: '{{component_name|title}}Page',
  data() {
    return {
      // Add your data here
    }
  },
  created() {
    // Component initialization
  },
  methods: {
    // Add your methods here
  }
}
</script>

<style scoped>
.{{component_name|lower}}-page {
  padding: 2rem 0;
}

.{{component_name|lower}}-page h1 {
  text-align: center;
  color: #2c3e50;
  margin-bottom: 2rem;
}
</style>
<template>
  <div class="{{component_name|lower}}-component">
    <h3>مكون {{component_name|title}}</h3>
    <p>مكون {{component_name|title}} جاهز للاستخدام.</p>
    <slot></slot>
  </div>
</template>

<script>
export default {
  name: '{{component_name|title}}',
  props: {
    // Add your props here
  },
  data() {
    return {
      // Add your data here
    }
  },
  methods: {
    // Add your methods here
  }
}
</script>

<style scoped>
.{{component_name|lower}}-component {
  padding: 1rem;
  border: 1px solid #ddd;
  border-radius: 8px;
  margin: 1rem 0;
}

.{{component_name|lower}}-component h3 {
  color: #2c3e50;
  margin-bottom: 0.5rem;
}
</style>
<template>
  <main class="home">
    <h2>Welcome User!</h2>
  </main>
</template>

<script setup>
import { useRouter } from 'vue-router';

const router = useRouter();

function handleSubmit() {
  router.push('/classes');
}
</script>

<style scoped>
.home {
  padding: 1rem;
  text-align: center;
}

.home h2 {
  font-size: 32px;
  margin-bottom: 1rem;
  color: #000E2F;
}
</style>
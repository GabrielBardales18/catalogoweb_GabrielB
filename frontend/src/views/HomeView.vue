<template>
  <div class="container mt-5 pt-5 text-center">
    <div class="p-5 bg-success bg-opacity-10 rounded-4 shadow-lg">
      <h1 class="display-4 fw-bold text-success">Bienvenido al Catálogo Web</h1>
      <p class="lead text-secondary">Administra productos, categorías y presentaciones de manera sencilla.</p>
      <router-link class="btn btn-success btn-lg mt-3" to="/login">
        Iniciar sesión
      </router-link>
    </div>
  </div>
</template>

<script>
export default { name: "HomeView" };
</script>

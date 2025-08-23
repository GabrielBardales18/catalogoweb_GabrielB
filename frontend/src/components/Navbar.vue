<template>
  <nav class="navbar navbar-expand-lg navbar-dark bg-success fixed-top shadow-sm">
    <div class="container">
      <router-link class="navbar-brand" to="/">Catálogo Web</router-link>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
        <span class="navbar-toggler-icon"></span>
      </button>

      <div class="collapse navbar-collapse" id="navbarNav">
        <ul class="navbar-nav me-auto">
          <li class="nav-item">
            <router-link class="nav-link" to="/">Inicio</router-link>
          </li>
          <li class="nav-item" v-if="isAuthenticated">
            <router-link class="nav-link" to="/categorias">Categorías</router-link>
          </li>
          <li class="nav-item" v-if="isAuthenticated">
            <router-link class="nav-link" to="/productos">Productos</router-link>
          </li>
        </ul>

        <ul class="navbar-nav ms-auto">
          <li class="nav-item" v-if="!isAuthenticated">
            <router-link class="nav-link btn btn-light text-success fw-bold ms-2" to="/login">Login</router-link>
          </li>
          <li class="nav-item dropdown" v-else>
            <a class="nav-link dropdown-toggle" href="#" role="button" data-bs-toggle="dropdown">
              {{ username }}
            </a>
            <ul class="dropdown-menu dropdown-menu-end">
              <li><a class="dropdown-item" href="#" @click.prevent="logout">Cerrar sesión</a></li>
            </ul>
          </li>
        </ul>
      </div>
    </div>
  </nav>
</template>

<script>
import { ref, computed } from "vue";

export default {
  name: "Navbar",
  setup() {
    const tokenKey = "access_token";
    const usernameKey = "username";

    const isAuthenticated = computed(() => !!localStorage.getItem(tokenKey));
    const username = ref(localStorage.getItem(usernameKey) || "Usuario");

    const logout = () => {
      localStorage.removeItem(tokenKey);
      localStorage.removeItem(usernameKey);
      username.value = "Usuario";
      window.location.href = "/login";
    };

    return { isAuthenticated, username, logout };
  },
};
</script>

<style scoped>
.navbar-brand {
  font-weight: 700;
}
.nav-link {
  transition: color 0.3s;
}
.nav-link:hover {
  color: #ffc107 !important;
}
</style>

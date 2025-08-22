<template>
  <div class="container mt-5">
    <h2>Login</h2>
    <form @submit.prevent="handleLogin">
      <input v-model="email" placeholder="Email" class="form-control mb-2" />
      <input v-model="password" type="password" placeholder="Password" class="form-control mb-2" />
      <button class="btn btn-primary" :disabled="loading">
        <span v-if="loading">Cargando...</span>
        <span v-else>Login</span>
      </button>
      <p v-if="error" class="text-danger mt-2">{{ error }}</p>
    </form>
  </div>
</template>

<script>
import { login } from "../api/auth";

export default {
  name: "LoginView",
  data() {
    return {
      email: "",
      password: "",
      loading: false,
      error: null
    };
  },
  methods: {
    async handleLogin() {
      this.loading = true;
      this.error = null;
      try {
        await login(this.email, this.password);
        this.$router.push("/categorias");
      } catch (err) {
        this.error = "Credenciales inválidas";
      } finally {
        this.loading = false;
      }
    }
  }
};
</script>

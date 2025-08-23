<template>
  <div class="container d-flex justify-content-center align-items-center" style="min-height: 90vh;">
    <div class="card shadow-lg rounded-4 w-100" style="max-width: 450px;">
      <div class="card-body p-4">
        <h3 class="text-center mb-4 fw-bold text-success">Iniciar sesión</h3>
        <form @submit.prevent="login">
          <div class="mb-3">
            <label class="form-label fw-semibold">Usuario</label>
            <input type="text" v-model="username" class="form-control form-control-lg" placeholder="Ingresa tu usuario" required>
          </div>
          <div class="mb-4">
            <label class="form-label fw-semibold">Contraseña</label>
            <input type="password" v-model="password" class="form-control form-control-lg" placeholder="********" required>
          </div>
          <button :disabled="loading" type="submit" class="btn btn-success w-100 btn-lg">
            <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>
            Iniciar sesión
          </button>
        </form>
        <div v-if="error" class="alert alert-danger mt-3 text-center">{{ error }}</div>
      </div>
    </div>
  </div>
</template>

<script>
import { loginUser } from "../api/auth";

export default {
  name: "LoginView",
  data() {
    return { username: "", password: "", error: "", loading: false };
  },
  methods: {
    async login() {
      this.error = "";
      this.loading = true;
      try {
        const response = await loginUser(this.username, this.password);
        localStorage.setItem("access_token", response.access_token);
        localStorage.setItem("username", this.username);
        this.$router.push("/categorias");
      } catch (err) {
        this.error = err.response?.data?.message || "Error al iniciar sesión";
      } finally {
        this.loading = false;
      }
    },
  },
};
</script>

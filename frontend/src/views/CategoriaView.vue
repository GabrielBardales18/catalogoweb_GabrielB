<template>
  <div class="container mt-5">
    <h2>Categorías</h2>

    <!-- Formulario Crear/Editar -->
    <form @submit.prevent="saveCategoria" class="mb-3">
      <input v-model="form.nombre" placeholder="Nombre" class="form-control mb-2" required />
      <input v-model="form.descripcion" placeholder="Descripción" class="form-control mb-2" />
      <button class="btn btn-success" :disabled="loading">
        <span v-if="loading">Guardando...</span>
        <span v-else>{{ editMode ? "Actualizar" : "Crear" }}</span>
      </button>
      <button v-if="editMode" class="btn btn-secondary ml-2" @click="cancelEdit">Cancelar</button>
    </form>

    <!-- Tabla de Categorías -->
    <table class="table table-bordered" v-if="categorias.length">
      <thead>
        <tr>
          <th>Nombre</th>
          <th>Descripción</th>
          <th>Acciones</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="cat in categorias" :key="cat.id">
          <td>{{ cat.nombre }}</td>
          <td>{{ cat.descripcion }}</td>
          <td>
            <button class="btn btn-primary btn-sm" @click="editCategoria(cat)">Editar</button>
            <button class="btn btn-danger btn-sm" @click="deleteCategoria(cat.id)">Eliminar</button>
          </td>
        </tr>
      </tbody>
    </table>

    <p v-else>No hay categorías registradas.</p>
  </div>
</template>

<script>
import http from "../api/http";

export default {
  name: "CategoriaView",
  data() {
    return {
      categorias: [],
      form: { nombre: "", descripcion: "" },
      loading: false,
      editMode: false,
      editId: null
    };
  },
  mounted() {
    this.fetchCategorias();
  },
  methods: {
    async fetchCategorias() {
      const res = await http.get("/categorias");
      this.categorias = res.data;
    },
    editCategoria(cat) {
      this.editMode = true;
      this.editId = cat.id;
      this.form.nombre = cat.nombre;
      this.form.descripcion = cat.descripcion;
    },
    cancelEdit() {
      this.editMode = false;
      this.editId = null;
      this.form = { nombre: "", descripcion: "" };
    },
    async saveCategoria() {
      this.loading = true;
      try {
        if (this.editMode) {
          await http.put(`/categorias/${this.editId}`, this.form);
        } else {
          await http.post("/categorias", this.form);
        }
        this.form = { nombre: "", descripcion: "" };
        this.editMode = false;
        this.fetchCategorias();
      } catch (err) {
        alert("Error al guardar la categoría");
      } finally {
        this.loading = false;
      }
    },
    async deleteCategoria(id) {
      if (!confirm("¿Seguro que quieres eliminar esta categoría?")) return;
      await http.delete(`/categorias/${id}`);
      this.fetchCategorias();
    }
  }
};
</script>

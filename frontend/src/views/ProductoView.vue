<template>
  <div class="container mt-5">
    <h2>Productos</h2>

    <!-- Formulario Crear/Editar -->
    <form @submit.prevent="saveProducto" class="mb-3">
      <input v-model="form.nombre" placeholder="Nombre" class="form-control mb-2" required />
      <input v-model.number="form.precio" placeholder="Precio" type="number" class="form-control mb-2" required />
      
      <select v-model="form.categoria_id" class="form-control mb-2" required>
        <option disabled value="">Seleccione Categoría</option>
        <option v-for="c in categorias" :key="c.id" :value="c.id">{{ c.nombre }}</option>
      </select>

      <select v-model="form.presentacion_id" class="form-control mb-2" required>
        <option disabled value="">Seleccione Presentación</option>
        <option v-for="p in presentaciones" :key="p.id" :value="p.id">{{ p.nombre }}</option>
      </select>

      <div class="form-check mb-2">
        <input type="checkbox" v-model="form.activo" class="form-check-input" id="activo">
        <label class="form-check-label" for="activo">Activo</label>
      </div>

      <button class="btn btn-success" :disabled="loading">
        <span v-if="loading">Guardando...</span>
        <span v-else>{{ editMode ? "Actualizar" : "Crear" }}</span>
      </button>
      <button v-if="editMode" class="btn btn-secondary ml-2" @click="cancelEdit">Cancelar</button>
    </form>

    <!-- Tabla de Productos -->
    <table class="table table-bordered" v-if="productos.length">
      <thead>
        <tr>
          <th>Nombre</th>
          <th>Precio</th>
          <th>Categoría</th>
          <th>Presentación</th>
          <th>Activo</th>
          <th>Acciones</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="prod in productos" :key="prod.id">
          <td>{{ prod.nombre }}</td>
          <td>{{ prod.precio }}</td>
          <td>{{ prod.categoria.nombre }}</td>
          <td>{{ prod.presentacion.nombre }}</td>
          <td>{{ prod.activo ? "Sí" : "No" }}</td>
          <td>
            <button class="btn btn-primary btn-sm" @click="editProducto(prod)">Editar</button>
            <button class="btn btn-danger btn-sm" @click="deleteProducto(prod.id)">Eliminar</button>
          </td>
        </tr>
      </tbody>
    </table>

    <p v-else>No hay productos registrados.</p>
  </div>
</template>

<script>
import http from "../api/http";

export default {
  name: "ProductoView",
  data() {
    return {
      productos: [],
      categorias: [],
      presentaciones: [],
      form: { nombre: "", precio: 0, categoria_id: "", presentacion_id: "", activo: true },
      loading: false,
      editMode: false,
      editId: null
    };
  },
  mounted() {
    this.fetchProductos();
    this.fetchCategorias();
    this.fetchPresentaciones();
  },
  methods: {
    async fetchProductos() {
      const res = await http.get("/productos");
      this.productos = res.data;
    },
    async fetchCategorias() {
      const res = await http.get("/categorias");
      this.categorias = res.data;
    },
    async fetchPresentaciones() {
      const res = await http.get("/presentaciones");
      this.presentaciones = res.data;
    },
    editProducto(prod) {
      this.editMode = true;
      this.editId = prod.id;
      this.form = { ...prod, categoria_id: prod.categoria.id, presentacion_id: prod.presentacion.id };
    },
    cancelEdit() {
      this.editMode = false;
      this.editId = null;
      this.form = { nombre: "", precio: 0, categoria_id: "", presentacion_id: "", activo: true };
    },
    async saveProducto() {
      this.loading = true;
      try {
        if (this.editMode) {
          await http.put(`/productos/${this.editId}`, this.form);
        } else {
          await http.post("/productos", this.form);
        }
        this.cancelEdit();
        this.fetchProductos();
      } catch (err) {
        alert("Error al guardar el producto");
      } finally {
        this.loading = false;
      }
    },
    async deleteProducto(id) {
      if (!confirm("¿Seguro que quieres eliminar este producto?")) return;
      await http.delete(`/productos/${id}`);
      this.fetchProductos();
    }
  }
};
</script>

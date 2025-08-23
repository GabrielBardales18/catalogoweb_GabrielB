<template>
  <div class="container mt-5 pt-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
      <h2>Categorías</h2>
      <button class="btn btn-success" @click="openForm">Agregar categoría</button>
    </div>

    <div v-if="categorias.length === 0" class="alert alert-info">No hay categorías disponibles.</div>

    <div v-else class="table-responsive">
      <table class="table table-striped table-hover shadow-sm rounded-4">
        <thead class="table-success">
          <tr>
            <th>ID</th>
            <th>Nombre</th>
            <th>Descripción</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="categoria in categorias" :key="categoria.id">
            <td>{{ categoria.id }}</td>
            <td>{{ categoria.nombre }}</td>
            <td>{{ categoria.descripcion }}</td>
            <td>
              <button class="btn btn-primary btn-sm me-2" @click="edit(categoria)">Editar</button>
              <button class="btn btn-danger btn-sm" @click="deleteCategoria(categoria.id)">Eliminar</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
export default {
  name: "CategoriaView",
  data() { return { categorias: [] }; },
  methods: {
    openForm() { /* abrir modal */ },
    edit(cat) { /* editar */ },
    deleteCategoria(id) { /* eliminar */ },
  },
  mounted() {
    // fetch API aquí
  },
};
</script>

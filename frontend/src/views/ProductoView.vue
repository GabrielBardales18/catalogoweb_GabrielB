<template>
  <div class="container mt-5 pt-4">
    <div class="d-flex justify-content-between align-items-center mb-3">
      <h2>Productos</h2>
      <button class="btn btn-success" @click="openForm">Agregar producto</button>
    </div>

    <div v-if="productos.length === 0" class="alert alert-info">No hay productos disponibles.</div>

    <div v-else class="table-responsive">
      <table class="table table-striped table-hover shadow-sm rounded-4">
        <thead class="table-success">
          <tr>
            <th>ID</th>
            <th>Nombre</th>
            <th>Descripción</th>
            <th>Precio</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="producto in productos" :key="producto.id">
            <td>{{ producto.id }}</td>
            <td>{{ producto.nombre }}</td>
            <td>{{ producto.descripcion }}</td>
            <td>${{ producto.precio }}</td>
            <td>
              <button class="btn btn-primary btn-sm me-2" @click="edit(producto)">Editar</button>
              <button class="btn btn-danger btn-sm" @click="deleteProducto(producto.id)">Eliminar</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
export default {
  name: "ProductoView",
  data() { return { productos: [] }; },
  methods: {
    openForm() { /* abrir modal */ },
    edit(prod) { /* editar */ },
    deleteProducto(id) { /* eliminar */ },
  },
  mounted() {
    // fetch API aquí
  },
};
</script>

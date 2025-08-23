import { createRouter, createWebHistory } from 'vue-router';

import HomeView from './views/HomeView.vue';
import LoginView from './views/LoginView.vue';
import CategoriaView from './views/CategoriaView.vue';
import ProductoView from './views/ProductoView.vue';

const routes = [
  { path: '/', component: HomeView },
  { path: '/login', component: LoginView },
  { path: '/categorias', component: CategoriaView },
  { path: '/productos', component: ProductoView },
];

const router = createRouter({
  history: createWebHistory(),
  routes
});

export default router;

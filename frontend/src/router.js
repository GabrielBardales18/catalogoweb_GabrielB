import { createRouter, createWebHistory } from "vue-router";
import HomeView from "./views/HomeView.vue";
import LoginView from "./views/LoginView.vue";
import CategoriaView from "./views/CategoriaView.vue";
import ProductoView from "./views/ProductoView.vue";

// Guard para rutas protegidas
function authGuard(to, from, next) {
  const token = localStorage.getItem("access_token");
  if (to.meta.requiresAuth && !token) {
    next({ name: "Login" });
  } else {
    next();
  }
}

const routes = [
  { path: "/", name: "Home", component: HomeView },
  { path: "/login", name: "Login", component: LoginView },
  { path: "/categorias", name: "Categorias", component: CategoriaView, meta: { requiresAuth: true } },
  { path: "/productos", name: "Productos", component: ProductoView, meta: { requiresAuth: true } }
];

const router = createRouter({
  history: createWebHistory(),
  routes
});

router.beforeEach(authGuard);

export default router;

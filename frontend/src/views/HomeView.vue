<script setup>
import { onMounted, ref } from 'vue'

const products = ref([])
const loading = ref(true)
const error = ref('')

onMounted(async () => {
  try {
    const res = await fetch('/api/products')
    if (!res.ok) throw new Error(`Server answered ${res.status}`)
    products.value = await res.json()
  } catch (e) {
    error.value = `Could not load products: ${e.message}. Is the backend running?`
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <main>
    <h1>Products</h1>
    <p v-if="loading">Loading…</p>
    <p v-else-if="error" class="error">{{ error }}</p>
    <p v-else-if="products.length === 0">No products yet.</p>
    <ul v-else class="grid">
      <li v-for="p in products" :key="p.id" class="card">
        <h2>{{ p.name }}</h2>
        <p>{{ p.description }}</p>
        <p class="price">${{ p.price }}</p>
        <p class="stock">{{ p.stock > 0 ? `${p.stock} in stock` : 'Out of stock' }}</p>
      </li>
    </ul>
  </main>
</template>

<style scoped>
.grid {
  list-style: none;
  padding: 0;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 1rem;
}
.card {
  border: 1px solid var(--color-border);
  border-radius: 8px;
  padding: 1rem;
}
.price {
  font-weight: 700;
  font-size: 1.2rem;
}
.stock {
  opacity: 0.7;
}
.error {
  color: #c0392b;
}
</style>

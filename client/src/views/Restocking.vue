<template>
  <div class="restocking">
    <div class="page-header">
      <h2>{{ t('restocking.title') }}</h2>
      <p>{{ t('restocking.description') }}</p>
    </div>

    <div v-if="loading" class="loading">{{ t('common.loading') }}</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else>
      <div class="card budget-card">
        <label for="budget-range" class="budget-label">{{ t('restocking.budget') }}</label>
        <div class="budget-controls">
          <input
            id="budget-range"
            v-model.number="budget"
            type="range"
            min="0"
            :max="maxBudget"
            step="50"
            class="budget-range"
          />
          <input
            v-model.number="budget"
            type="number"
            min="0"
            :max="maxBudget"
            step="50"
            class="budget-number"
            :aria-label="t('restocking.budget')"
          />
        </div>
        <div class="budget-hint">{{ t('restocking.maxBudget', { amount: money(maxBudget) }) }}</div>
      </div>

      <div class="stats-grid">
        <div class="stat-card">
          <div class="stat-label">{{ t('restocking.budget') }}</div>
          <div class="stat-value">{{ money(budget) }}</div>
        </div>
        <div class="stat-card info">
          <div class="stat-label">{{ t('restocking.recommendedTotal') }}</div>
          <div class="stat-value">{{ money(totalCost) }}</div>
        </div>
        <div class="stat-card success">
          <div class="stat-label">{{ t('restocking.remaining') }}</div>
          <div class="stat-value">{{ money(remaining) }}</div>
        </div>
        <div class="stat-card warning">
          <div class="stat-label">{{ t('restocking.itemCount') }}</div>
          <div class="stat-value">{{ items.length }}</div>
        </div>
      </div>

      <div class="card">
        <div class="card-header">
          <h3 class="card-title">{{ t('restocking.recommendedItems') }} ({{ items.length }})</h3>
          <button
            type="button"
            class="place-order-btn"
            :disabled="items.length === 0 || submitting || updating"
            @click="placeOrder"
          >
            {{ submitting ? t('restocking.placing') : t('restocking.placeOrder') }}
          </button>
        </div>

        <div v-if="orderError" class="error" role="alert">{{ orderError }}</div>
        <div v-if="placedOrder" class="order-confirmation" role="status">
          {{ t('restocking.orderPlaced', {
            orderNumber: placedOrder.order_number,
            date: formatDate(placedOrder.expected_delivery)
          }) }}
          <router-link to="/orders">{{ t('restocking.viewOrders') }}</router-link>
        </div>

        <div v-if="items.length === 0" class="empty-state">{{ t('restocking.empty') }}</div>
        <div v-else class="table-container">
          <table>
            <thead>
              <tr>
                <th>{{ t('restocking.table.sku') }}</th>
                <th>{{ t('restocking.table.name') }}</th>
                <th>{{ t('restocking.table.quantity') }}</th>
                <th>{{ t('restocking.table.unitCost') }}</th>
                <th>{{ t('restocking.table.lineTotal') }}</th>
                <th>{{ t('restocking.table.leadTime') }}</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="item in items" :key="item.item_sku">
                <td><strong>{{ item.item_sku }}</strong></td>
                <td>{{ translateProductName(item.item_name) }}</td>
                <td>{{ item.quantity.toLocaleString() }}</td>
                <td>{{ moneyDecimals(item.unit_cost) }}</td>
                <td><strong>{{ moneyDecimals(item.line_total) }}</strong></td>
                <td>{{ item.lead_time_days }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, watch, onMounted, onBeforeUnmount } from 'vue'
import { api } from '../api'
import { useI18n } from '../composables/useI18n'
import { formatCurrency, formatCurrencyWithDecimals } from '../utils/currency'

export default {
  name: 'Restocking',
  setup() {
    const { t, currentCurrency, currentLocale, translateProductName } = useI18n()

    const loading = ref(true)
    const error = ref(null)
    const updating = ref(false)
    const submitting = ref(false)
    const orderError = ref(null)
    const placedOrder = ref(null)

    const maxBudget = ref(0)
    const budget = ref(0)
    const items = ref([])
    const totalCost = ref(0)
    const remaining = ref(0)

    let ready = false
    let timer = null
    let requestId = 0

    const money = (amount) => formatCurrency(amount, currentCurrency.value)
    const moneyDecimals = (amount) => formatCurrencyWithDecimals(amount, currentCurrency.value, 2)

    const formatDate = (dateString) => {
      const locale = currentLocale.value === 'ja' ? 'ja-JP' : 'en-US'
      return new Date(dateString).toLocaleDateString(locale, {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
      })
    }

    const applyRecommendations = (data) => {
      maxBudget.value = data.max_budget
      items.value = data.items
      totalCost.value = data.total_cost
      remaining.value = data.remaining_budget
    }

    const loadRecommendations = async () => {
      const id = ++requestId
      try {
        const data = await api.getRestockRecommendations(budget.value)
        if (id !== requestId) return // a newer request superseded this one
        applyRecommendations(data)
        error.value = null
      } catch (err) {
        if (id !== requestId) return
        error.value = t('restocking.loadFailed') + ': ' + err.message
      } finally {
        if (id === requestId) updating.value = false
      }
    }

    watch(budget, (value) => {
      if (!ready) return
      const clamped = Math.min(Math.max(Number(value) || 0, 0), maxBudget.value)
      if (clamped !== value) {
        budget.value = clamped
        return
      }
      updating.value = true
      placedOrder.value = null
      orderError.value = null
      // Debounce so dragging the slider does not fire a request per step
      clearTimeout(timer)
      timer = setTimeout(loadRecommendations, 250)
    })

    const placeOrder = async () => {
      submitting.value = true
      orderError.value = null
      placedOrder.value = null
      try {
        placedOrder.value = await api.createRestockOrder(budget.value)
      } catch (err) {
        orderError.value = t('restocking.orderFailed') + ': ' + (err.response?.data?.detail || err.message)
      } finally {
        submitting.value = false
      }
    }

    onMounted(async () => {
      try {
        // Budget 0 is only used to learn max_budget so the default budget can be derived
        const initial = await api.getRestockRecommendations(0)
        maxBudget.value = initial.max_budget
        budget.value = Math.round(initial.max_budget / 2 / 50) * 50
        await loadRecommendations()
      } catch (err) {
        error.value = t('restocking.loadFailed') + ': ' + err.message
      } finally {
        ready = true
        loading.value = false
      }
    })

    onBeforeUnmount(() => clearTimeout(timer))

    return {
      t,
      loading,
      error,
      updating,
      submitting,
      orderError,
      placedOrder,
      maxBudget,
      budget,
      items,
      totalCost,
      remaining,
      money,
      moneyDecimals,
      formatDate,
      placeOrder,
      translateProductName
    }
  }
}
</script>

<style scoped>
.budget-card {
  padding: 1.25rem;
  margin-bottom: 1.5rem;
}

.budget-label {
  display: block;
  font-weight: 600;
  color: #0f172a;
  margin-bottom: 0.75rem;
}

.budget-controls {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.budget-range {
  flex: 1;
}

.budget-number {
  width: 8rem;
  padding: 0.5rem 0.75rem;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  font-size: 0.875rem;
  color: #0f172a;
}

.budget-hint {
  margin-top: 0.5rem;
  font-size: 0.813rem;
  color: #64748b;
}

.place-order-btn {
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 6px;
  background: #0f172a;
  color: white;
  font-size: 0.875rem;
  font-weight: 500;
  cursor: pointer;
}

.place-order-btn:disabled {
  background: #94a3b8;
  cursor: not-allowed;
}

.order-confirmation {
  margin: 0 1.5rem 1rem;
  padding: 0.75rem 1rem;
  background: #f0fdf4;
  border: 1px solid #bbf7d0;
  border-radius: 6px;
  color: #166534;
  font-size: 0.875rem;
}

.order-confirmation a {
  margin-left: 0.5rem;
  color: #2563eb;
  font-weight: 500;
}

.empty-state {
  padding: 2rem;
  text-align: center;
  color: #64748b;
}
</style>

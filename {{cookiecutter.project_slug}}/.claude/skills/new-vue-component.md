# Skill: New Vue Component

Procedure for creating a Vue.js component in {{ cookiecutter.project_name }}.

## When to Use
When the user needs a new Vue component, composable, view, or Pinia store.

## Decision: Component vs Composable vs Store

| What you need | Where it goes |
|---|---|
| Reusable UI piece | `frontend/src/components/<Name>.vue` |
| Page/Route view | `frontend/src/modules/<feature>/views/<Name>View.vue` |
| Reusable logic (no UI) | `frontend/src/composables/use<Name>.{% if cookiecutter.use_typescript == 'y' %}ts{% else %}js{% endif %}` |
| Cross-component state | `frontend/src/stores/<name>.{% if cookiecutter.use_typescript == 'y' %}ts{% else %}js{% endif %}` |

## Component Procedure

### Step 1 — Define the Interface
Before writing code:
- What props does this component accept?
- What events does it emit?
- Does it need local state or does it read from a store?
- Does it call an API? (if yes → use a service, never raw axios)

### Step 2 — Create the Component
{% if cookiecutter.use_typescript == 'y' %}
```vue
<script setup lang="ts">
import { ref, computed } from 'vue'
import type { PropType } from 'vue'

interface Props {
  items: Item[]
  loading?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  loading: false,
})

const emit = defineEmits<{
  select: [item: Item]
  close: []
}>()

// Local state
const selected = ref<Item | null>(null)

// Computed
const hasItems = computed(() => props.items.length > 0)

// Methods
function handleSelect(item: Item) {
  selected.value = item
  emit('select', item)
}
</script>

<template>
  <div>
    <!-- template here -->
  </div>
</template>
```
{% else %}
```vue
<script setup>
import { ref, computed, defineProps, defineEmits } from 'vue'

const props = defineProps({
  items: { type: Array, required: true },
  loading: { type: Boolean, default: false },
})

const emit = defineEmits(['select', 'close'])

const selected = ref(null)
const hasItems = computed(() => props.items.length > 0)

function handleSelect(item) {
  selected.value = item
  emit('select', item)
}
</script>

<template>
  <div>
    <!-- template here -->
  </div>
</template>
```
{% endif %}

Rules:
- `<script setup>` only (no Options API, no `export default {}`)
- No prop mutation — emit events instead
- Always handle loading state and error state in the template
- Never call `axios` directly — use `frontend/src/services/`

### Step 3 — Composable (if reusable logic needed)
{% if cookiecutter.use_typescript == 'y' %}
```typescript
// frontend/src/composables/useFeature.ts
export function useFeature(id: number): {
  data: Ref<FeatureData | null>
  loading: Ref<boolean>
  error: Ref<string | null>
  fetch: () => Promise<void>
} {
  const data = ref<FeatureData | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)

  async function fetch() {
    loading.value = true
    error.value = null
    try {
      data.value = await featureService.get(id)
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Unknown error'
    } finally {
      loading.value = false
    }
  }

  return { data, loading, error, fetch }
}
```
{% else %}
```javascript
// frontend/src/composables/useFeature.js
export function useFeature(id) {
  const data = ref(null)
  const loading = ref(false)
  const error = ref(null)

  async function fetch() {
    loading.value = true
    error.value = null
    try {
      data.value = await featureService.get(id)
    } catch (e) {
      error.value = e?.message ?? 'Unknown error'
    } finally {
      loading.value = false
    }
  }

  return { data, loading, error, fetch }
}
```
{% endif %}
{% if cookiecutter.use_typescript == 'y' %}
- Explicit return type annotation required on all composables
- No `any` — use `unknown` and narrow, or define interfaces
{% endif %}
- Always expose `loading` and `error` state
- Handle errors in the composable, not in the component

### Step 4 — Route (if it's a view)
Add to `frontend/src/modules/<feature>/router.{% if cookiecutter.use_typescript == 'y' %}ts{% else %}js{% endif %}`:
```javascript
{
  path: '/feature',
  name: 'feature',
  component: () => import('./views/FeatureView.vue'),
  meta: { requiresAuth: true },
}
```

### Step 5 — Tests
```
frontend/src/__tests__/<Name>.test.{% if cookiecutter.use_typescript == 'y' %}ts{% else %}js{% endif %}
```

For composables:
```javascript
import { useFeature } from '../composables/useFeature'
// test loading state, error state, success state
```

For components:
```javascript
import { mount } from '@vue/test-utils'
import MyComponent from '../MyComponent.vue'

test('renders items', () => {
  const wrapper = mount(MyComponent, { props: { items: [{ id: 1 }] } })
  expect(wrapper.findAll('[data-testid="item"]')).toHaveLength(1)
})
```

### Step 6 — Verify
```bash
make test-frontend
make lint-frontend
```

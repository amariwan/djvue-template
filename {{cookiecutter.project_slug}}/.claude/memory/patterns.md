---
name: coding-patterns
description: Project-specific coding patterns and conventions for {{ cookiecutter.project_name }}
metadata:
  type: project
---

# Coding Patterns — {{ cookiecutter.project_name }}

## Backend Patterns

### New Django App
```
backend/apps/<name>/
  __init__.py
  models.py
  admin.py
  serializers/
    __init__.py
    <resource>.py
  views/
    __init__.py
    <resource>.py
  urls.py
  tests/
    __init__.py
    test_<resource>.py
  migrations/
    __init__.py
```
Register in `INSTALLED_APPS` as `apps.<name>`.

### Standard ViewSet
```python
class ResourceViewSet(viewsets.ModelViewSet):
    serializer_class = ResourceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Resource.objects.filter(owner=self.request.user)
```

### Standard Serializer
```python
class ResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resource
        fields = ['id', 'name', 'created_at']
        read_only_fields = ['id', 'created_at']
```

## Frontend Patterns
{% if cookiecutter.use_typescript == 'y' %}
### Service Function (TypeScript)
```typescript
// frontend/src/services/<resource>.ts
import api from './api'
import type { Resource } from '@/types'

export const resourceService = {
  async list(): Promise<Resource[]> {
    const { data } = await api.get<Resource[]>('/resources/')
    return data
  },
  async create(payload: Omit<Resource, 'id'>): Promise<Resource> {
    const { data } = await api.post<Resource>('/resources/', payload)
    return data
  },
}
```

### Composable (TypeScript)
```typescript
// frontend/src/composables/useResource.ts
export function useResource(): {
  items: Ref<Resource[]>
  loading: Ref<boolean>
  error: Ref<string | null>
  fetch: () => Promise<void>
} {
  const items = ref<Resource[]>([])
  const loading = ref(false)
  const error = ref<string | null>(null)

  async function fetch() {
    loading.value = true
    error.value = null
    try {
      items.value = await resourceService.list()
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Error'
    } finally {
      loading.value = false
    }
  }

  return { items, loading, error, fetch }
}
```
{% else %}
### Service Function
```javascript
// frontend/src/services/<resource>.js
import api from './api'

export const resourceService = {
  async list() {
    const { data } = await api.get('/resources/')
    return data
  },
}
```

### Composable
```javascript
export function useResource() {
  const items = ref([])
  const loading = ref(false)
  const error = ref(null)

  async function fetch() {
    loading.value = true
    error.value = null
    try {
      items.value = await resourceService.list()
    } catch (e) {
      error.value = e?.message ?? 'Error'
    } finally {
      loading.value = false
    }
  }

  return { items, loading, error, fetch }
}
```
{% endif %}

### Component Template Structure
```vue
<script setup{% if cookiecutter.use_typescript == 'y' %} lang="ts"{% endif %}>
// 1. imports
// 2. props / emits
// 3. store / composables
// 4. local state (ref/reactive)
// 5. computed
// 6. lifecycle hooks
// 7. methods
</script>

<template>
  <!-- loading state first -->
  <!-- error state second -->
  <!-- content last -->
</template>
```

## Test Patterns

### Backend (pytest)
```python
import pytest
from rest_framework.test import APIClient

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def user(db):
    from apps.users.models import User
    return User.objects.create_user(email='test@example.com', password='pass')

def test_list_resources(api_client, user):
    api_client.force_authenticate(user)
    response = api_client.get('/api/v1/resources/')
    assert response.status_code == 200
```

### Frontend (vitest)
```javascript
import { describe, it, expect } from 'vitest'
import { mount } from '@vue/test-utils'
import MyComponent from '../MyComponent.vue'

describe('MyComponent', () => {
  it('renders items', () => {
    const wrapper = mount(MyComponent, {
      props: { items: [{ id: 1, name: 'Test' }] }
    })
    expect(wrapper.findAll('[data-testid="item"]')).toHaveLength(1)
  })
})
```

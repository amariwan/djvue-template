# Anti-Patterns — {{ cookiecutter.project_name }}

AI agents: these are mistakes that have been explicitly rejected in this codebase.
Do not introduce these patterns, even if they seem simpler.

---

## Backend Anti-Patterns

### ❌ Raw SQL without explanation
```python
# WRONG
users = User.objects.raw("SELECT * FROM users WHERE active = 1")
```
```python
# RIGHT
users = User.objects.filter(is_active=True)
```
Use the ORM. If raw SQL is truly necessary, add a comment explaining why.

### ❌ `fields = '__all__'` in Serializers
```python
# WRONG — exposes all fields including internal ones
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'
```
```python
# RIGHT — explicit field list
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'full_name', 'created_at']
        read_only_fields = ['id', 'created_at']
```

### ❌ Missing `permission_classes`
```python
# WRONG — relies on global default (may be permissive)
class OrderView(APIView):
    def get(self, request):
        ...
```
```python
# RIGHT — explicit every time
class OrderView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        ...
```

### ❌ N+1 queries
```python
# WRONG — 1 query for orders + 1 query per order for user
for order in Order.objects.all():
    print(order.user.email)
```
```python
# RIGHT
for order in Order.objects.select_related('user').all():
    print(order.user.email)
```

### ❌ Business logic in views
```python
# WRONG — view doing too much
class OrderView(APIView):
    def post(self, request):
        order = Order.objects.create(...)
        send_confirmation_email(order)
        update_inventory(order)
        charge_payment(order)
        return Response(...)
```
```python
# RIGHT — view orchestrates, service does the work
class OrderView(APIView):
    def post(self, request):
        serializer = OrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = OrderService.create(serializer.validated_data, user=request.user)
        return Response(OrderSerializer(order).data, status=201)
```

### ❌ Secrets in code
```python
# WRONG
STRIPE_KEY = "sk_live_abc123"
```
```python
# RIGHT
STRIPE_KEY = env("STRIPE_KEY")
```

---

## Frontend Anti-Patterns
{% if cookiecutter.use_typescript == 'y' %}
### ❌ `any` type
```typescript
// WRONG — defeats TypeScript
function process(data: any) { ... }
const response: any = await api.get('/orders')
```
```typescript
// RIGHT
interface Order { id: number; total: number }
async function fetchOrders(): Promise<Order[]> { ... }
```
{% endif %}

### ❌ Direct axios in components
```javascript
// WRONG — auth headers, error handling duplicated everywhere
const response = await axios.get('/api/v1/orders/', {
  headers: { Authorization: `Bearer ${token}` }
})
```
```javascript
// RIGHT — use the service layer
import { orderService } from '@/services/orders'
const orders = await orderService.list()
```

### ❌ Prop mutation
```javascript
// WRONG — mutating props causes Vue warnings and unpredictable behavior
const props = defineProps(['items'])
function addItem(item) {
  props.items.push(item)  // ❌
}
```
```javascript
// RIGHT — emit event to parent
const emit = defineEmits(['add'])
function addItem(item) {
  emit('add', item)
}
```

### ❌ Options API
```javascript
// WRONG — Options API is not used in this project
export default {
  data() { return { count: 0 } },
  methods: { increment() { this.count++ } }
}
```
```javascript
// RIGHT — Composition API with <script setup>
const count = ref(0)
function increment() { count.value++ }
```

### ❌ Store for local state
```javascript
// WRONG — local component state in a global store
const uiStore = defineStore('ui', () => {
  const modalOpen = ref(false)  // Only used in one component
})
```
```javascript
// RIGHT — local state stays local
const modalOpen = ref(false)
```

### ❌ Missing loading/error states
```javascript
// WRONG — no feedback while fetching
onMounted(() => { orders.value = await orderService.list() })
```
```javascript
// RIGHT
const orders = ref([])
const loading = ref(false)
const error = ref(null)
onMounted(async () => {
  loading.value = true
  try { orders.value = await orderService.list() }
  catch (e) { error.value = e.message }
  finally { loading.value = false }
})
```

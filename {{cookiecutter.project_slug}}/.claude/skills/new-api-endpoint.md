# Skill: New Django REST API Endpoint

Step-by-step procedure for adding a new endpoint to {{ cookiecutter.project_name }}.

## When to Use
When the user needs a new backend API endpoint — CRUD resource, custom action, or one-off endpoint.

## Procedure

### Step 1 — Identify the Shape
Before writing code, define:
- HTTP method + path (e.g. `POST /api/v1/orders/`)
- Request body fields and their types
- Response shape (fields returned)
- Who is allowed to call this? (auth required? owner only? admin only?)

### Step 2 — Model (if new data)
File: `backend/apps/<app>/models.py`
- Add the model or new fields
- Add `__str__`, `Meta.ordering`, and `db_index=True` on filtered fields
- Run: `make makemigrations` then `make migrate`

### Step 3 — Serializer
File: `backend/apps/<app>/serializers/<resource>.py`
```python
class ResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resource
        fields = ['id', 'field1', 'field2', 'created_at']
        read_only_fields = ['id', 'created_at']

    def validate_field1(self, value):
        # explicit field validation
        return value
```
- Always list `fields` explicitly (never `fields = '__all__'`)
- Mark auto-set fields as `read_only_fields`
- Add `validate_<field>` for business-rule validation

### Step 4 — View
File: `backend/apps/<app>/views/<resource>.py`

**For CRUD resources** use `ModelViewSet`:
```python
class ResourceViewSet(viewsets.ModelViewSet):
    serializer_class = ResourceSerializer
    permission_classes = [IsAuthenticated]
    queryset = Resource.objects.select_related('owner')

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user)
```

**For custom endpoints** use `APIView`:
```python
class ResourceActionView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = ResourceSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = do_thing(serializer.validated_data)
        return Response(result, status=status.HTTP_200_OK)
```

Rules:
- `permission_classes` required on every view (never rely on defaults)
- Use `serializer.is_valid(raise_exception=True)` — never `if valid` manually
- Return consistent response shapes

### Step 5 — URL Registration
File: `backend/apps/<app>/urls.py`
```python
router = DefaultRouter()
router.register(r'resources', ResourceViewSet)
urlpatterns = router.urls
```
Then include in `backend/config/urls.py` if not already present.
{% if cookiecutter.use_drf_spectacular == 'y' %}
### Step 6 — Schema Annotation
Add `@extend_schema` decorators to document request/response:
```python
from drf_spectacular.utils import extend_schema

@extend_schema(request=ResourceSerializer, responses=ResourceSerializer)
def create(self, request):
    ...
```
{% endif %}
### Step 7 — Tests
File: `backend/apps/<app>/tests/test_<resource>.py`

Required test cases:
```python
def test_create_resource_success(api_client, user):
    api_client.force_authenticate(user)
    response = api_client.post('/api/v1/resources/', data={...})
    assert response.status_code == 201

def test_create_resource_unauthenticated(api_client):
    response = api_client.post('/api/v1/resources/', data={...})
    assert response.status_code == 401

def test_create_resource_invalid_data(api_client, user):
    api_client.force_authenticate(user)
    response = api_client.post('/api/v1/resources/', data={'field1': ''})
    assert response.status_code == 400

def test_list_returns_only_own_resources(api_client, user, other_user):
    # verify queryset filtering
    ...
```

### Step 8 — Verify
```bash
make test-backend
make lint-backend
```

Both must pass before moving to frontend or `/pr`.

# API contract (initial)

Base: `/api/v1/`

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health/` | Health check |
| POST | `/auth/register/` | Register 18+ account; age assurance remains pending |
| GET | `/auth/me/` | Current account |
| GET/PUT | `/preferences/` | FWB preferences |
| GET | `/profiles/` | List visible profiles (authenticated) |
| GET | `/discovery/feed/` | Eligible discovery feed; requires age assurance |
| POST | `/discovery/like/` | Like; reciprocal like creates match |
| POST | `/discovery/pass/` | Pass profile |
| GET | `/matches/` | Current user's active matches |
| GET | `/conversations/` | Current user's conversations |
| GET | `/conversations/{id}/` | Conversation messages |
| GET/POST | `/blocks/` | List/create blocks |
| POST | `/reports/` | Report a user |
| GET/PATCH | `/privacy/settings/` | Privacy settings |
| GET | `/plans/` | Active membership plans |
| GET/POST | `/subscriptions/` | Current subscriptions / free-plan enrollment |
| GET | `/schema/` | OpenAPI schema |
| GET | `/docs/` | Swagger UI |

JWT authentication is enabled by DRF SimpleJWT. Token obtain/refresh endpoints can be added through `TokenObtainPairView` and `TokenRefreshView` before the client authentication flow is completed.

WebSocket: `/ws/conversations/{conversation_id}/` (authenticated session middleware in this starter; production JWT WebSocket middleware is required).

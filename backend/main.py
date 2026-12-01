from contextlib import asynccontextmanager

from fastapi import APIRouter, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi_canon import Composition, ErrorOptions, Feature

from app.config.database.app_database import app_database_engine, app_database_init
from app.routes.documents.document_router import document_router
from app.routes.roles.roles_router import roles_router
from app.routes.tenants.tenant_routes import tenant_routes
from app.routes.users.user_routes import users_routes

api_version: str = "v1"


# app lifespan
@asynccontextmanager
async def app_life_span(app: FastAPI):
    await app_database_init()
    yield
    await app_database_engine.dispose()


app = FastAPI(
    version=api_version,
    title="Document Analyser",
    description="Modern document analyser using fastapi and sveltekit",
    lifespan=app_life_span,
)


# we will mount the static files here
app.mount(
    "/api/media",
    StaticFiles(directory="static/media"),
    name="static",
)

base_router = APIRouter()

base_router.include_router(router=roles_router, prefix="/api/roles", tags=["Roles"])
base_router.include_router(
    router=tenant_routes, prefix="/api/tenants", tags=["Tenants"]
)
base_router.include_router(router=users_routes, prefix="/api/users", tags=["Users"])
base_router.include_router(
    router=document_router, prefix="/api/documents", tags=["Documents"]
)

# configuring the api errors using composition
composition = Composition(
    features=[Feature(name="api", routers=[base_router])],
    errors=ErrorOptions(
        type_base="https://api.example.com/problems",
        include_http_exceptions=True,
        include_unhandled_error=True,
        include_validation_error=True,
    ),
)

# wbase_appe will configure the cors here
origins = ["http://localhost:5173", "http://localhost:8080"]

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=origins,
    allow_headers=["*"],
    allow_methods=["*"],
)

app = composition.build(app=app)

from fastapi import FastAPI
from routes import base, data_endpoints, nlp_endpoints
from motor.motor_asyncio import AsyncIOMotorClient
from contextlib import asynccontextmanager
from helper.config import get_settings   # from dotenv import load_dotenv # load_dotenv(".env")
from stores.llm.LLMProviderFactory import LLMProviderFactory
from stores.vectordb.VectorDBProviderFactory import VectorDBProviderFactory
from stores.llm.templates.template_parser import TemplateParser


@asynccontextmanager
async def lifespan(app: FastAPI):
    #startup
    settings= get_settings()
    app.mongo_conn=AsyncIOMotorClient(settings.MONGODP_URL)
    app.db_client=app.mongo_conn[settings.MONGODP_DATABASE]

    llm_provider_factory=LLMProviderFactory(settings)
    vector_provider_factory=VectorDBProviderFactory(settings)

    # generation client
    app.generation_client=llm_provider_factory.create(provider=settings.GENERATION_BACKEND)

    if app.generation_client is None:
        raise ValueError(
        f"Unsupported generation backend: {settings.GENERATION_BACKEND}"
    )
    app.generation_client.set_generation_model(model_id=settings.GENERATION_MODEL_ID)

    # embedding client
    app.embedding_client=llm_provider_factory.create(provider=settings.EMBEDDING_BACKEND)

    if app.embedding_client is None:
        raise ValueError(
        f"Unsupported embedding backend: {settings.EMBEDDING_BACKEND}"
    )
    app.embedding_client.set_embedding_model(model_id=settings.EMBEDDING_MODEL_ID,
                                              embedding_size=settings.EMBEDDING_MODEL_SIZE)

    # vector db client
    app.vectordb_client=vector_provider_factory.creat(provider=settings.VECTOR_DB_BACKEND)
    app.vectordb_client.connect()

    # template_parser
    app.template_parser=TemplateParser(
        language=settings.primary_language,
        default_language=settings.default_language
    )


    yield

    # Shutdown
    app.mongo_conn.close()
    app.vectordb_client.disconnect()

    
app=FastAPI(lifespan=lifespan)

app.include_router(base.base_router)
app.include_router(data_endpoints.data_router)
app.include_router(nlp_endpoints.nlp_router)


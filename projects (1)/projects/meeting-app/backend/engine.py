from config import settings
from connect_args import connect_args # pyright: ignore[reportMissingImports]


from sqlalchemy import Engine, create_engine


engine: Engine = create_engine(settings.DATABASE_URL, connect_args=connect_args)
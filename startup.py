from fastapi import (FastAPI,
                     Request)
from orm_sessions import SessionMakerForORM
from models import IMDB

app = FastAPI()
session = SessionMakerForORM().get_session()


@app.put('/insert-data/')
async def insert_data(request:Request):
    payload = await request.json()
    session_obj = session()
    for rec in payload:
        session_obj.add(IMDB(
            _id=rec['_id']['$oid'],
            popularity=rec.get('99popularity'),
            genre=str(rec.get('genre')),
            director=rec.get('director'),
            imdb_score=rec.get('imdb_score'),
            name=rec.get('name'),
            awards_won=rec.get('awards_won'),
            runtime_minutes=rec.get('runtime_minutes')
        ))
        session_obj.commit()
    session_obj.close()
    return {'status': 'data inserted successfully'}

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask 
import redis 
import os


app = Flask(__name__)

redis_client = redis.Redis(
    host=os.getenv('REDIS_HOST', 'redis'),
    port=int(os.getenv('REDIS_PORT', '6379'))             

)



@app.route('/')
def greeting(): 
    return 'Hello there! Welcome to my web application.'

@app.route('/count')
def show_count():
    count = redis_client.incr('visits')
    return f'The visit count is {count}.'



if __name__ == '__main__':
    app.run(host='0.0.0.0',port=5000)



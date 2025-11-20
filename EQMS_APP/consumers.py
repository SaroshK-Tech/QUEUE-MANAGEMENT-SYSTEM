import asyncio
import json
from channels.consumer import SyncConsumer, AsyncConsumer
from channels.db import database_sync_to_async
from asgiref.sync import async_to_sync
from channels.exceptions import StopConsumer
from .models import *
from time import sleep

class Counts(SyncConsumer):
    #when cloent opens a connection
    def websocket_connect(self, event):
        print('Websocket Connected...', event)
        self.send({
            'type':'websocket.accept'
        })

    #when server received data from client
    def websocket_receive(self, event):
        print(event['text'])
        #counterall = counter.objects.filter(CounterName='CashCounter')
        counterall = counter.objects.all()
        for counts in counterall:
            data_tabs=json.dumps({'CR':counts.CounterRoom,'CN':counts.CounterName, 'CH':counts.CounterHead, 'CHU': counts.CounterHeadUrdu,'CS':counts.ServingNumber,'CID':counts.id})
            self.send({
                'type':'websocket.send',
                'text':data_tabs
                
            })

        # for i in range(10):
        #     await self.send({
        #         'type': 'websocket.send',
        #         'text':str(i)
        #     })
            asyncio.sleep(1)
    
    #When Client Closed connection or disconnected or lost
    def websocket_disconnect(self,event):
        raise StopConsumer()

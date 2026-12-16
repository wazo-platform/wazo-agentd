# Copyright 2019-2026 The Wazo Authors  (see the AUTHORS file)
# SPDX-License-Identifier: GPL-3.0-or-later

import requests


class AmidClient:
    def __init__(self, host, port):
        self._host = host
        self._port = port

    def url(self, *parts):
        return f'http://{self._host}:{self._port}/{"/".join(parts)}'

    def set_queuepause(self):
        url = self.url('_set_response_action')
        body = {'response': 'QueuePause', 'content': []}
        requests.post(url, json=body)

    def set_queueadd(self):
        url = self.url('_set_response_action')
        body = {'response': 'QueueAdd', 'content': [{'Response': 'Success'}]}
        requests.post(url, json=body)

    def set_queueremove(self):
        url = self.url('_set_response_action')
        body = {'response': 'QueueRemove', 'content': [{'Response': 'Success'}]}
        requests.post(url, json=body)

    def set_queueremove_error(self, message):
        url = self.url('_set_response_action')
        body = {
            'response': 'QueueRemove',
            'content': [{'Response': 'Error', 'Message': message}],
        }
        requests.post(url, json=body)

    def set_userevent(self):
        url = self.url('_set_response_action')
        body = {'response': 'UserEvent', 'content': []}
        requests.post(url, json=body)

    def set_command(self, response_lines):
        url = self.url('_set_response_action')
        body = {'response': 'Command', 'content': {'response': response_lines}}
        requests.post(url, json=body)

    def get_requests(self):
        url = self.url('_requests')
        response = requests.get(url)
        response.raise_for_status()
        return response.json()

    def reset(self):
        url = self.url('_reset')
        requests.post(url)

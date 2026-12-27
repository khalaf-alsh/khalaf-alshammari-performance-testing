import http from 'k6/http';
import { check, sleep } from 'k6';
import exec from 'k6/execution';

const config = JSON.parse(open('../../../config/local.json'));
const users = JSON.parse(open('../data/users.json'));
export const options = {
  vus: config.vus, iterations: config.iterations,
  thresholds: {
    http_req_duration: ['p(95)<2500'],
    http_req_failed: ['rate<0.01'],
    http_reqs: ["rate>20"],
    checks: ['rate==1'],
  },
};

export default function () {
  const user = users[exec.scenario.iterationInTest % users.length];
  const response = http.post('http://127.0.0.1:' + config.port + '/login',
    JSON.stringify(user), {headers: {'Content-Type': 'application/json'}, timeout: '5s'});
  check(response, {
    'HTTP 200': r => r.status === 200,
    'authenticated correct user': r => r.status === 200 &&
      r.json('authenticated') === true && r.json('username') === user.username,
  });
  sleep(0.3 + Math.random() * 0.3);
}

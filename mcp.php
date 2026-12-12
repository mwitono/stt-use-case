<?php
// Minimal read-only MCP server (Streamable HTTP, JSON responses).
ini_set('display_errors', '0');
function send($status, $body = null) {
    http_response_code($status);
    header('Cache-Control: no-store');
    if ($body !== null) { header('Content-Type: application/json'); echo json_encode($body, JSON_UNESCAPED_UNICODE); }
    exit;
}
function fail($status, $id, $code, $message) {
    send($status, ['jsonrpc' => '2.0', 'id' => $id, 'error' => ['code' => $code, 'message' => $message]]);
}
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { header('Allow: POST'); send(405); }
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
if ($origin !== '' && parse_url($origin, PHP_URL_HOST) !== preg_replace('/:\d+$/', '', $_SERVER['HTTP_HOST'] ?? '')) send(403);
$raw = file_get_contents('php://input', false, null, 0, 16385);
if (strlen($raw) > 16384) send(413);
$msg = json_decode($raw, true, 16);
if (!is_array($msg) || ($msg['jsonrpc'] ?? '') !== '2.0' || !is_string($msg['method'] ?? null)) fail(400, null, -32600, 'Invalid request');
if (!array_key_exists('id', $msg)) send(202);
$id = $msg['id'];
$params = is_array($msg['params'] ?? null) ? $msg['params'] : [];
$tools = [
    'get_services' => ['List the services STT Solusindo offers.', 'services'],
    'get_success_stories' => ['List published client success stories.', 'stories'],
    'get_contact' => ['Get email, phone, WhatsApp and office address.', 'contact'],
];
switch ($msg['method']) {
    case 'initialize':
        $v = $params['protocolVersion'] ?? '';
        $result = ['protocolVersion' => in_array($v, ['2025-06-18', '2025-03-26'], true) ? $v : '2025-06-18',
                   'capabilities' => ['tools' => new stdClass()], 'serverInfo' => ['name' => 'stt-solusindo', 'version' => '1.0.0']];
        break;
    case 'ping':
        $result = new stdClass();
        break;
    case 'tools/list':
        $list = [];
        foreach ($tools as $name => $t) {
            $list[] = ['name' => $name, 'description' => $t[0], 'annotations' => ['readOnlyHint' => true],
                       'inputSchema' => ['type' => 'object', 'properties' => new stdClass()]];
        }
        $result = ['tools' => $list];
        break;
    case 'tools/call':
        $name = $params['name'] ?? '';
        if (!is_string($name) || !isset($tools[$name])) fail(200, $id, -32602, 'Unknown tool');
        $data = json_decode(file_get_contents(__DIR__ . '/agent-data.json'), true);
        $result = ['content' => [['type' => 'text', 'text' => json_encode($data[$tools[$name][1]], JSON_UNESCAPED_UNICODE)]]];
        break;
    default:
        fail(200, $id, -32601, 'Method not found');
}
send(200, ['jsonrpc' => '2.0', 'id' => $id, 'result' => $result]);

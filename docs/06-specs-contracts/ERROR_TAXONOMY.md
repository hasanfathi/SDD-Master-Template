# Canonical Error Taxonomy

Every external boundary returns a predictable, typed error envelope with **zero** leaked stack traces, SQL fragments, or secrets.

## Standard JSON Error Envelope
```json
{
  "error": {
    "code": "INVALID_ARGUMENT",
    "message": "Human-readable safe summary.",
    "retryable": false,
    "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736",
    "details": [
      { "field": "limit", "issue": "must be between 1 and 100" }
    ]
  }
}
```

## Canonical Error Codes
| Code | HTTP | Retryable? | Meaning |
| :--- | :--- | :--- | :--- |
| `INVALID_ARGUMENT` | 400 | No | Validation failed or malformed input |
| `UNAUTHENTICATED` | 401 | No | Missing, expired, or invalid credentials |
| `FORBIDDEN` | 403 | No | Authenticated caller lacks required permission |
| `NOT_FOUND` | 404 | No | Requested resource does not exist (or hidden for AuthZ safety) |
| `CONFLICT` | 409 | Conditional | Duplicate key, version mismatch, or invalid state transition |
| `PAYLOAD_TOO_LARGE` | 413 | No | Request exceeds configured limit |
| `RATE_LIMITED` | 429 | Yes (backoff) | Quota/rate limit exceeded (`Retry-After` header) |
| `DEPENDENCY_UNAVAILABLE` | 502 / 503 | Yes (backoff) | Downstream dependency failed or circuit breaker open |
| `TIMEOUT` | 504 | Conditional* | Operation exceeded deadline (*only safe to retry if idempotent) |
| `INTERNAL_ERROR` | 500 | Conditional* | Unexpected fault — log full context internally with `trace_id` |

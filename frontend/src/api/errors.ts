type FastApiError = {
  detail?: string | Array<{ msg?: string }>
}

export function getApiErrorMessage(error: unknown, response: Response): string {
  if (typeof error === 'object' && error !== null && 'detail' in error) {
    const detail = (error as FastApiError).detail

    if (typeof detail === 'string') {
      return detail
    }

    if (Array.isArray(detail)) {
      const messages = detail
        .map((item) => item.msg)
        .filter((message): message is string => Boolean(message))

      if (messages.length > 0) {
        return messages.join(' ')
      }
    }
  }

  return `The request failed (${response.status} ${response.statusText}).`
}

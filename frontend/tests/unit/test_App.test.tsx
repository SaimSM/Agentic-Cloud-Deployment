import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';
import App from '../../src/App';

// Mock the fetch API
global.fetch = jest.fn((url, options) => {
  if (url.includes('/api/test_user_id/chat')) {
    if (options.method === 'POST') {
      const body = JSON.parse(options.body as string);
      return Promise.resolve({
        ok: true,
        json: () => Promise.resolve({
          response: `AI Echo: ${body.message}`,
          conversation_history: [
            { role: 'user', content: body.message },
            { role: 'assistant', content: `AI Echo: ${body.message}` },
          ],
        }),
      });
    }
  }
  return Promise.reject(new Error('not found'));
}) as jest.Mock;

describe('App Component', () => {
  test('renders chat interface', () => {
    render(<App />);
    expect(screen.getByText(/Chat with AI/i)).toBeInTheDocument();
    expect(screen.getByPlaceholderText(/Type your message.../i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /Send/i })).toBeInTheDocument();
  });

  test('sends message and displays response', async () => {
    render(<App />);
    const inputElement = screen.getByPlaceholderText(/Type your message.../i);
    const sendButton = screen.getByRole('button', { name: /Send/i });

    fireEvent.change(inputElement, { target: { value: 'Hello' } });
    fireEvent.click(sendButton);

    expect(inputElement).toHaveValue(''); // Input should be cleared

    await waitFor(() => {
      expect(screen.getByText(/You: Hello/i)).toBeInTheDocument();
      expect(screen.getByText(/AI: AI Echo: Hello/i)).toBeInTheDocument();
    });
  });

  test('displays error message on fetch failure', async () => {
    (global.fetch as jest.Mock).mockImplementationOnce(() =>
      Promise.resolve({ ok: false, status: 500, json: () => Promise.resolve({}) })
    );

    render(<App />);
    const inputElement = screen.getByPlaceholderText(/Type your message.../i);
    const sendButton = screen.getByRole('button', { name: /Send/i });

    fireEvent.change(inputElement, { target: { value: 'Error Test' } });
    fireEvent.click(sendButton);

    await waitFor(() => {
      expect(screen.getByText(/AI: Error: Could not get a response./i)).toBeInTheDocument();
    });
  });
});

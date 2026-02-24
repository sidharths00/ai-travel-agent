import { useState, useRef, useEffect } from 'react';
import {
  Box,
  TextField,
  IconButton,
  Paper,
  Typography,
  Card,
  CardContent,
  Grid,
  CircularProgress,
  Alert,
} from '@mui/material';
import SendIcon from '@mui/icons-material/Send';
import { Message, TravelSuggestion } from '../types';
import TravelSuggestions from './TravelSuggestions';
import { config } from '../config';

const Chat = () => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [suggestions, setSuggestions] = useState<TravelSuggestion | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const messagesEndRef = useRef<null | HTMLDivElement>(null);
  const [conversationId, setConversationId] = useState<string | null>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSend = async () => {
    if (!input.trim() || loading) return;

    setLoading(true);
    setError(null);

    // Add user message to chat
    const userMessage = { role: 'user', content: input };
    setMessages((prev) => [...prev, userMessage]);
    setInput('');

    try {
      const response = await fetch(`${config.endpoints.chat}/message`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message: input,
          conversation_id: conversationId,
        }),
      });

      if (!response.ok) {
        throw new Error(`Server responded with status: ${response.status}`);
      }

      const data = await response.json();
      
      // Add assistant message to chat
      setMessages((prev) => [...prev, { role: 'assistant', content: data.response }]);
      
      // Update conversation ID
      setConversationId(data.conversation_id);
      
      // Update travel suggestions if available
      if (data.travel_suggestions) {
        setSuggestions(data.travel_suggestions);
      }
    } catch (error) {
      console.error('Error sending message:', error);
      setError('Failed to send message. Please try again.');
      setMessages((prev) => [
        ...prev,
        { role: 'assistant', content: 'Sorry, I encountered an error. Please try again.' },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (event: React.KeyboardEvent) => {
    if (event.key === 'Enter' && !event.shiftKey) {
      event.preventDefault();
      handleSend();
    }
  };

  return (
    <Box sx={{ height: '100%', display: 'flex', flexDirection: 'row' }}>
      {/* Chat Section */}
      <Box sx={{ flex: 1, display: 'flex', flexDirection: 'column', p: 2 }}>
        {error && (
          <Alert severity="error" sx={{ mb: 2 }} onClose={() => setError(null)}>
            {error}
          </Alert>
        )}
        
        {/* Messages */}
        <Paper
          sx={{
            flex: 1,
            mb: 2,
            p: 2,
            overflow: 'auto',
            bgcolor: 'grey.50',
          }}
        >
          {messages.map((message, index) => (
            <Card
              key={index}
              sx={{
                mb: 2,
                ml: message.role === 'assistant' ? 0 : 'auto',
                mr: message.role === 'assistant' ? 'auto' : 0,
                maxWidth: '80%',
                bgcolor: message.role === 'assistant' ? 'primary.light' : 'secondary.light',
              }}
            >
              <CardContent>
                <Typography color="white">{message.content}</Typography>
              </CardContent>
            </Card>
          ))}
          <div ref={messagesEndRef} />
        </Paper>

        {/* Input */}
        <Grid container spacing={1}>
          <Grid item xs>
            <TextField
              fullWidth
              multiline
              maxRows={4}
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Type your message..."
              variant="outlined"
              disabled={loading}
            />
          </Grid>
          <Grid item>
            <IconButton
              color="primary"
              onClick={handleSend}
              sx={{ height: '100%' }}
              disabled={loading}
            >
              {loading ? <CircularProgress size={24} /> : <SendIcon />}
            </IconButton>
          </Grid>
        </Grid>
      </Box>

      {/* Suggestions Section */}
      {suggestions && (
        <Box sx={{ width: 300, borderLeft: 1, borderColor: 'grey.200', p: 2 }}>
          <TravelSuggestions suggestions={suggestions} />
        </Box>
      )}
    </Box>
  );
};

export default Chat;

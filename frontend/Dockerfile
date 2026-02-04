# Use a Node.js base image
FROM node:18-alpine

# Set working directory
WORKDIR /app

# Copy package.json and package-lock.json (if exists)
COPY frontend/package*.json ./

# Install dependencies
RUN npm install

# Copy the rest of the application code
COPY frontend/. .

# Build the application (if applicable for a production build)
# RUN npm run build

# Expose the port the frontend runs on
EXPOSE 3000

# Command to run the application (e.g., development server or static file server)
CMD ["npm", "start"]

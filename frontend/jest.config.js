/** @type {import('ts-jest').JestConfigWithTsJest} */
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'jsdom', // or 'node' if testing Node.js environments
  moduleNameMapper: {
    '\.(css|less|scss|sass)$': 'identity-obj-proxy', // Handle CSS imports
    '\.(gif|ttf|eot|svg|png)$': '<rootDir>/__mocks__/fileMock.js', // Handle static assets
  },
  setupFilesAfterEnv: [], // e.g., ['<rootDir>/setupTests.ts'] for react testing library
};

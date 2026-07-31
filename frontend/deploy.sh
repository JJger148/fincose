#!/bin/bash
TOKEN="vck_6uFCrQ2LNvCdIKyJi6RoXXruccX2md48RVMg4snxZdwpUF3yXx263Cau"
echo "Building frontend..."
npm run build
echo "Checking Vercel CLI auth..."
mkdir -p ~/.vercel
echo "$TOKEN" > ~/.vercel/auth.json
npx vercel deploy --token "$TOKEN" --yes 2>&1

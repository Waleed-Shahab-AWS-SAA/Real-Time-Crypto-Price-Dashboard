🚀 Advance Project: Real-Time Crypto Price Dashboard 🚀

I’m excited to share a project I recently built: a Real-Time Crypto Price Dashboard using AWS services!

What it does:
 💹 Fetches Bitcoin prices every minute via a Lambda function
 💾 Stores them in DynamoDB for historical data
 🌐 Exposes the data through an API Gateway endpoint for easy access
 📊 Optional: Visualizes prices in real-time using Amazon QuickSight or a custom dashboard

Tech stack:
AWS Lambda – serverless function to fetch and store BTC data
DynamoDB – fast, scalable database for price history
API Gateway (HTTP API) – exposes a real-time endpoint
EventBridge – schedules Lambda every minute
Optional Visualization – Amazon QuickSight or custom HTML/JS dashboard

Key Features:
Serverless architecture ensures minimal maintenance
Real-time updates and historical price tracking
Easy API access for integration with dashboards or apps
This project demonstrates how serverless AWS services can be combined to build a fully functional, scalable, and cost-efficient solution for real-time data applications.

💡 If you’re building data pipelines or dashboards, this approach is a great way to get started with serverless architectures.

# 0008 - Swapable Ai model at sidecar boundary

**Status:** Accepted
**Date:** 2026-07-05

## Context
When building an AI-powered application, tightly coupling the core business logic to a single, specific AI model introduces significant scalability and operational risks. If the application relies exclusively on one model, we face the question: what happens if that model becomes unavailable, its performance degrades, or its pricing structure changes unfavorably? This tight coupling limits our ability to adapt and scale effectively.

## Decision
We will design the application with a swappable AI model architecture at the sidecar boundary. The pricing, availability, and capability of any specific AI model are external factors that can directly impact the core system. By abstracting the model integration behind a sidecar pattern, we treat the AI model as an interchangeable dependency. This ensures that the core application remains insulated from changes in the AI provider ecosystem.

## Consequences
- (+) **Vendor Agnosticism:** We avoid vendor lock-in, enabling us to switch AI providers or models (e.g., from OpenAI to Anthropic, or to local open-source models) without modifying the core application code.
- (+) **Cost Optimization:** We can route requests to different models based on the task's complexity or current pricing.
- (+) **Resilience:** If a primary AI provider experiences an outage, we can fall back to a secondary provider to ensure uninterrupted service.
- (+) **Future-Proofing:** As new AI models are released, we can rapidly integrate and test them with minimal friction.
- (-) **Increased Complexity:** Implementing a sidecar pattern for model abstraction introduces additional infrastructure overhead and complexity in request routing and payload normalization.
- (-) **Feature Lowest Common Denominator:** Abstracting across different models might make it harder to seamlessly leverage highly specific, provider-unique features.

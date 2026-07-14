const test = require("node:test");
const assert = require("node:assert/strict");

const {
  hasActiveSubscription,
  resolveDashboardAccess,
  buildGuestTokenPayload,
  createPortalAccessResponse,
} = require("../src/portal_access_demo/portalAccess");

test("active and trialing subscriptions are accepted", () => {
  assert.equal(hasActiveSubscription({ subscriptionStatus: "active" }), true);
  assert.equal(hasActiveSubscription({ subscriptionStatus: "trialing" }), true);
  assert.equal(hasActiveSubscription({ subscriptionStatus: "past_due" }), false);
});

test("unauthenticated users cannot access dashboards", () => {
  const result = resolveDashboardAccess(null);
  assert.equal(result.allowed, false);
  assert.equal(result.reason, "authentication_required");
});

test("inactive subscriptions require upgrade", () => {
  const result = resolveDashboardAccess({
    id: 101,
    subscriptionStatus: "canceled",
    plan: "starter",
  });

  assert.equal(result.allowed, false);
  assert.equal(result.reason, "subscription_required");
});

test("growth users resolve to growth dashboard", () => {
  const result = resolveDashboardAccess({
    id: 101,
    subscriptionStatus: "active",
    plan: "growth",
  });

  assert.equal(result.allowed, true);
  assert.equal(result.dashboardSlug, "growth-market-intelligence");
});

test("guest token payload is public-safe and dashboard-scoped", () => {
  const user = {
    id: 101,
    firstName: "Demo",
    lastName: "User",
    subscriptionStatus: "active",
    plan: "enterprise",
  };

  const access = resolveDashboardAccess(user);
  const payload = buildGuestTokenPayload(user, access);

  assert.equal(payload.user.username, "public-safe-user-101");
  assert.equal(payload.resources[0].type, "dashboard");
  assert.equal(payload.resources[0].id, "enterprise-analytics-suite");
  assert.deepEqual(payload.rls, []);
});

test("portal access response returns 200 for active users", () => {
  const response = createPortalAccessResponse({
    id: 7,
    subscriptionStatus: "trialing",
    plan: "starter",
  });

  assert.equal(response.statusCode, 200);
  assert.equal(response.body.ok, true);
  assert.equal(response.body.dashboard.slug, "starter-trade-overview");
});

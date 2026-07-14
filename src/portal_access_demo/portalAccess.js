const PLAN_DASHBOARDS = Object.freeze({
  starter: {
    dashboardSlug: "starter-trade-overview",
    dashboardTitle: "Starter Trade Overview",
  },
  growth: {
    dashboardSlug: "growth-market-intelligence",
    dashboardTitle: "Growth Market Intelligence",
  },
  enterprise: {
    dashboardSlug: "enterprise-analytics-suite",
    dashboardTitle: "Enterprise Analytics Suite",
  },
});

function hasActiveSubscription(user) {
  return ["active", "trialing"].includes(user?.subscriptionStatus);
}

function resolveDashboardAccess(user) {
  if (!user || !user.id) {
    return {
      allowed: false,
      reason: "authentication_required",
    };
  }

  if (!hasActiveSubscription(user)) {
    return {
      allowed: false,
      reason: "subscription_required",
    };
  }

  const plan = user.plan || "starter";
  const dashboard = PLAN_DASHBOARDS[plan];

  if (!dashboard) {
    return {
      allowed: false,
      reason: "unknown_plan",
    };
  }

  return {
    allowed: true,
    plan,
    dashboardSlug: dashboard.dashboardSlug,
    dashboardTitle: dashboard.dashboardTitle,
  };
}

function buildGuestTokenPayload(user, dashboardAccess) {
  if (!dashboardAccess.allowed) {
    throw new Error("Cannot create token payload without dashboard access.");
  }

  return {
    user: {
      username: `public-safe-user-${user.id}`,
      first_name: user.firstName || "Public",
      last_name: user.lastName || "Demo",
    },
    resources: [
      {
        type: "dashboard",
        id: dashboardAccess.dashboardSlug,
      },
    ],
    rls: [],
    metadata: {
      plan: dashboardAccess.plan,
      source: "public-safe-case-study",
    },
  };
}

function createPortalAccessResponse(user) {
  const dashboardAccess = resolveDashboardAccess(user);

  if (!dashboardAccess.allowed) {
    return {
      statusCode: dashboardAccess.reason === "authentication_required" ? 401 : 403,
      body: {
        ok: false,
        reason: dashboardAccess.reason,
      },
    };
  }

  return {
    statusCode: 200,
    body: {
      ok: true,
      dashboard: {
        slug: dashboardAccess.dashboardSlug,
        title: dashboardAccess.dashboardTitle,
      },
      guestTokenPayload: buildGuestTokenPayload(user, dashboardAccess),
    },
  };
}

module.exports = {
  PLAN_DASHBOARDS,
  hasActiveSubscription,
  resolveDashboardAccess,
  buildGuestTokenPayload,
  createPortalAccessResponse,
};

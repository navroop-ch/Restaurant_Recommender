export type BudgetTier = "low" | "medium" | "high";

export type PreferenceRequest = {
  location: string;
  budget: BudgetTier;
  cuisines: string[];
  minimum_rating: number;
  additional_preferences: string[];
  top_n: number;
};

export type RestaurantMatch = {
  restaurant_name: string;
  location: string | null;
  cuisine: string | null;
  estimated_cost: number | null;
  rating: number | null;
  shortlist_score: number;
  score_breakdown: Record<string, unknown>;
};

export type ShortlistResponse = {
  total_candidates: number;
  returned_candidates: number;
  filters_applied: Record<string, unknown>;
  results: RestaurantMatch[];
};



-- ============================================================
-- 14 - One-off: drop the old dimension copies from gen27_aa_streaming
--
-- The dimensions moved to workspace.gen27_aa_warehouse (doc/warehouse.md).
-- Run this ONCE, only after:
--   1. 01, 02, 08, 09, 10, 11 have created and loaded the dimensions
--      in gen27_aa_warehouse, and 03 and 13 return PASS;
--   2. the pipeline has run with "Full refresh all", so silver's foreign
--      key points to gen27_aa_warehouse.dim_store;
--   3. the app has been redeployed (it reads gen27_aa_warehouse).
-- Idempotent: IF EXISTS.
-- ============================================================

DROP TABLE IF EXISTS workspace.gen27_aa_streaming.dim_client;

DROP TABLE IF EXISTS workspace.gen27_aa_streaming.dim_product;

DROP TABLE IF EXISTS workspace.gen27_aa_streaming.dim_store;

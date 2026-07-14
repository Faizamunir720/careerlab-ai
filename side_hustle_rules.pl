% side_hustle_rules.pl (V2 - Deep Taxonomy)
% Defines semantic relationships between skills for intelligent matching.

% ==========================================
% TECHNOLOGY & DEVELOPMENT
% ==========================================
related_skill(html, web_dev).
related_skill(css, web_dev).
related_skill(javascript, web_dev).
related_skill(web_dev, programming).
related_skill(python, programming).
related_skill(javascript, programming).
related_skill(typescript, web_dev).
related_skill(react, web_dev).
related_skill(node_js, web_dev).
related_skill(next_js, web_dev).
related_skill(tailwind_css, web_dev).
related_skill(responsive_design, web_dev).
related_skill(debugging, web_dev).

related_skill(zapier, automation).
related_skill(make, automation).
related_skill(integromat, automation).
related_skill(automation, logic).
related_skill(process_mapping, logic).
related_skill(system_thinking, logic).

related_skill(blockchain, fintech).
related_skill(smart_contracts, fintech).
related_skill(crypto, fintech).

related_skill(linux_basics, networking).
related_skill(penetration_testing, cybersecurity).
related_skill(wireshark, cybersecurity).
related_skill(cybersecurity_basics, technical_safety).

% ==========================================
% CREATIVE & DESIGN
% ==========================================
related_skill(canva, design_basics).
related_skill(photoshop, design_tools).
related_skill(illustrator, design_tools).
related_skill(figma, design_tools).
related_skill(ui_design, design).
related_skill(ux_design, design).
related_skill(graphic_design, design).
related_skill(layout_design, design).
related_skill(typography, design).
related_skill(color_theory, design).

related_skill(video_editing, video_production).
related_skill(premiere_pro, video_production).
related_skill(capcut, video_production).
related_skill(after_effects, video_production).
related_skill(motion_graphics, video_production).
related_skill(pacing, video_production).

related_skill(photography, visual_content).
related_skill(photo_editing, visual_content).
related_skill(videography, visual_content).
related_skill(lighting, visual_content).

% ==========================================
% WRITING & MARKETING
% ==========================================
related_skill(copywriting, marketing_writing).
related_skill(content_writing, marketing_writing).
related_skill(seo_basics, marketing_writing).
related_skill(marketing_writing, marketing).
related_skill(branding, marketing).
related_skill(engagement_strategy, marketing).
related_skill(ad_copy, marketing).

related_skill(writing, content_creation).
related_skill(storytelling, content_creation).
related_skill(ghostwriting, content_creation).
related_skill(technical_writing, documentation).
related_skill(editing, writing).
related_skill(grammar, writing).

related_skill(social_media_trends, marketing).
related_skill(tiktok, marketing).
related_skill(reels, marketing).
related_skill(instagram, marketing).

% ==========================================
% BUSINESS & FINANCE
% ==========================================
related_skill(quickbooks, accounting).
related_skill(xero, accounting).
related_skill(bookkeeping, bookkeeping).
related_skill(excel, data_analysis).
related_skill(sql, data_analysis).
related_skill(tableau, data_analysis).
related_skill(financial_literacy, financial_logic).

% ==========================================
% SOFT SKILLS & HUMAN
% ==========================================
related_skill(communication, soft_skills).
related_skill(patience, soft_skills).
related_skill(reliability, soft_skills).
related_skill(organization, soft_skills).
related_skill(problem_solving, logic).
related_skill(attention_to_detail, logic).
related_skill(customer_service, soft_skills).

% ==========================================
% CORE LOGIC RULES
% ==========================================

% rule: exact_match(U, R)
exact_match(U, U).

% rule: direct_relation(A, B)
direct_relation(A, B) :- related_skill(A, B).
direct_relation(A, B) :- related_skill(B, A).

% rule: transitive_match_up(Specific, Concept)
% Is Specific a type of Concept? (e.g., react -> web_dev -> programming)
transitive_match_up(S, C) :- related_skill(S, C).
transitive_match_up(S, C) :- related_skill(S, M), related_skill(M, C).

% rule: transitive_match_down(Concept, Specific)
% Does user have Concept that covers Specific? (e.g., programming -> react)
transitive_match_down(C, S) :- related_skill(S, C).
transitive_match_down(C, S) :- related_skill(M, C), related_skill(S, M).

% rule: match_skill(U, R)
% 1. Exact match
match_skill(U, R) :- exact_match(U, R).
% 2. Direct relation
match_skill(U, R) :- direct_relation(U, R).
% 3. User has specific, job needs general (User is overqualified or has a subset)
match_skill(U, R) :- transitive_match_up(U, R).
% 4. User has general, job needs specific (User has foundational knowledge)
match_skill(U, R) :- transitive_match_down(U, R).

% rule: get_related(S, Related)
% Used for "Smart Suggest" in frontend
get_related(S, R) :- related_skill(S, R).
get_related(S, R) :- related_skill(R, S).
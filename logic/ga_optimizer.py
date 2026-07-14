import random
import copy
from logic.data import CAREER_DATABASE
from logic.csp_solver import csp_solver


class PathOptimizer:
    """
    Optimizes career paths using a hidden Genetic Algorithm
    while preserving the original external API and output schema.
    """

    # ===========================
    # PUBLIC API (UNCHANGED)
    # ===========================
    def optimize_roadmap(self, base_roadmap, missing_skills, target_career=None):

        # ---- Flatten base roadmap ----
        all_ordered_skills = []
        for q in base_roadmap:
            all_ordered_skills.extend(q['skills'])

        # ---- GA per track ----
        ideal_groups = self._ga_optimize(
            all_ordered_skills,
            capacity=2,
            mode="ideal",
            target_career=target_career
        )

        fast_groups = self._ga_optimize(
            all_ordered_skills,
            capacity=3,
            mode="fast",
            target_career=target_career
        )

        # ---- Core / Backup filtering (UNCHANGED behavior) ----
        career_data = CAREER_DATABASE.get(target_career, {})
        target_skills_data = career_data.get('skills', {})

        core_skills = []
        for skill_obj in all_ordered_skills:
            name = skill_obj['name']
            s_data = target_skills_data.get(name, {})
            importance = s_data.get('importance', 1.0)
            if importance > 0.75 or name not in target_skills_data:
                core_skills.append(skill_obj)

        backup_groups = self._ga_optimize(
            core_skills,
            capacity=2,
            mode="core",
            target_career=target_career
        )

        # ---- Convert GA output to original roadmap format ----
        return {
            "Ideal": self._groups_to_roadmap(ideal_groups),
            "Fast_Track": self._groups_to_roadmap(fast_groups),
            "Core_Backup": self._groups_to_roadmap(backup_groups)
        }

    # ===========================
    # GA CORE
    # ===========================
    def _ga_optimize(self, skills, capacity, mode, target_career):
        if not skills:
            return []

        POP_SIZE = 30
        GENERATIONS = 40
        MUTATION_RATE = 0.15 if mode == "fast" else 0.1

        population = [self._random_chromosome(skills, capacity) for _ in range(POP_SIZE)]

        for _ in range(GENERATIONS):
            scored = [(self._fitness(c, capacity, mode, target_career), c) for c in population]
            scored.sort(key=lambda x: x[0], reverse=True)

            # Elitism
            new_population = [copy.deepcopy(scored[i][1]) for i in range(4)]

            while len(new_population) < POP_SIZE:
                p1 = self._tournament(scored)
                p2 = self._tournament(scored)
                child = self._crossover(p1, p2, capacity)

                if random.random() < MUTATION_RATE:
                    self._mutate(child, capacity)

                new_population.append(child)

            population = new_population

        best = max(population, key=lambda c: self._fitness(c, capacity, mode, target_career))
        return best

    # ===========================
    # CHROMOSOME HELPERS
    # ===========================
    def _random_chromosome(self, skills, capacity):
        shuffled = skills[:]
        random.shuffle(shuffled)
        return [shuffled[i:i + capacity] for i in range(0, len(shuffled), capacity)]

    def _crossover(self, p1, p2, capacity):
        flat1 = [s for g in p1 for s in g]
        flat2 = [s for g in p2 for s in g]

        cut = random.randint(1, len(flat1) - 1)
        child_flat = flat1[:cut]

        for s in flat2:
            if s not in child_flat:
                child_flat.append(s)

        return [child_flat[i:i + capacity] for i in range(0, len(child_flat), capacity)]

    def _mutate(self, chromosome, capacity):
        flat = [s for g in chromosome for s in g]
        i, j = random.sample(range(len(flat)), 2)
        flat[i], flat[j] = flat[j], flat[i]
        chromosome[:] = [flat[i:i + capacity] for i in range(0, len(flat), capacity)]

    def _tournament(self, scored):
        return random.choice(scored[:10])[1]

    # ===========================
    # FITNESS FUNCTION
    # ===========================
    def _fitness(self, chromosome, capacity, mode, target_career):
        score = 0
        career_data = CAREER_DATABASE.get(target_career, {})
        skill_data = career_data.get("skills", {})

        for q_index, group in enumerate(chromosome):
            # Capacity fitness
            score += 10 if len(group) <= capacity else -20

            for skill in group:
                name = skill['name']
                importance = skill_data.get(name, {}).get("importance", 0.8)

                # High importance earlier is better
                score += importance * (len(chromosome) - q_index)

        # Fast track rewards parallelism
        if mode == "fast":
            score += len(chromosome) * 5

        # Core track penalizes length
        if mode == "core":
            score -= len(chromosome) * 8

        return score

    # ===========================
    # OUTPUT CONVERSION (UNCHANGED)
    # ===========================
    def _groups_to_roadmap(self, groups):
        roadmap = []
        current_q = 1

        for g in groups:
            roadmap.append({
                "quarter": current_q,
                "skills": g,
                "months": csp_solver.decompose_quarter(g, current_q)
            })
            current_q += 1

        return roadmap


# ---- singleton ----
path_optimizer = PathOptimizer()
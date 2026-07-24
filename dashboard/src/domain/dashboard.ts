export interface DashboardIndicators {
  total_acidentes: number;
  total_mortos: number;
  total_feridos_graves: number;
  total_feridos_leves: number;
  total_vitimas: number;
  acidentes_fatais: number;
  percentual_acidentes_fatais: number;
  indice_gravidade_total: number;
  indice_gravidade_medio: number;
  municipios_com_acidentes: number;
  rodovias: number;
}

export interface MonthlyMetric {
  mes_numero: number;
  mes_nome: string;
  acidentes: number;
  mortos: number;
  feridos_graves: number;
  feridos_leves: number;
  indice_gravidade: number;
  acidentes_fatais: number;
  taxa_fatalidade_percentual: number;
}

export interface RoadMetric {
  rodovia: string;
  acidentes: number;
  mortos: number;
  feridos_graves: number;
  feridos_leves: number;
  total_vitimas: number;
  indice_gravidade: number;
  acidentes_fatais: number;
  taxa_fatalidade_percentual: number;
  gravidade_media: number;
}

export interface DashboardData {
  indicators: DashboardIndicators;
  monthly: MonthlyMetric[];
  roads: RoadMetric[];
}

export interface DashboardRepository {
  getIndicators(): Promise<DashboardIndicators>;
  getMonthlyMetrics(): Promise<MonthlyMetric[]>;
  getRoadMetrics(): Promise<RoadMetric[]>;
}

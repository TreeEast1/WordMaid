type TemplateCardProps = {
  id: string;
  name: string;
  description: string;
  category: string;
  scenarios: string[];
  isDefault?: boolean;
};

export function TemplateCard({ id, name, description, category, scenarios, isDefault }: TemplateCardProps) {
  return (
    <div className="panel p-5">
      <div className="flex items-start justify-between gap-4">
        <div>
          <div className="text-lg font-semibold text-slate-950">{name}</div>
          <div className="mt-1 text-sm text-slate-600">{description}</div>
        </div>
        {isDefault ? <span className="rounded-full bg-blue-50 px-3 py-1 text-xs font-semibold text-blue-700">默认模板</span> : null}
      </div>
      <div className="mt-4 flex flex-wrap gap-2">
        <span className="rounded-full bg-slate-100 px-3 py-1 text-xs text-slate-700">{category}</span>
        {scenarios.map((scenario) => (
          <span key={`${id}-${scenario}`} className="rounded-full bg-slate-100 px-3 py-1 text-xs text-slate-700">
            {scenario}
          </span>
        ))}
      </div>
    </div>
  );
}

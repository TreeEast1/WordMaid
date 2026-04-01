type Issue = {
  type: string;
  location: string;
  expected: string;
  actual: string;
  severity: string;
  suggestion: string;
};

export function IssueTable({ issues }: { issues: Issue[] }) {
  return (
    <div className="overflow-hidden rounded-2xl border border-slate-200 bg-white">
      <div className="overflow-x-auto">
        <table className="min-w-full text-left text-sm">
          <thead className="bg-slate-50 text-slate-600">
            <tr>
              {["问题类型", "位置", "期望", "实际", "等级", "建议"].map((item) => (
                <th key={item} className="px-4 py-3 font-medium">
                  {item}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {issues.map((issue, index) => (
              <tr key={`${issue.type}-${index}`} className="border-t border-slate-100 align-top">
                <td className="px-4 py-3 text-slate-900">{issue.type}</td>
                <td className="px-4 py-3 text-slate-600">{issue.location}</td>
                <td className="px-4 py-3 text-slate-600">{issue.expected}</td>
                <td className="px-4 py-3 text-slate-600">{issue.actual}</td>
                <td className="px-4 py-3">
                  <span className="rounded-full bg-slate-100 px-2.5 py-1 text-xs font-medium text-slate-700">
                    {issue.severity}
                  </span>
                </td>
                <td className="px-4 py-3 text-slate-600">{issue.suggestion}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

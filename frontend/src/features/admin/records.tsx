import { useState } from "react";
import { Plus, Pencil } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import {
  money,
  useData,
  useSave,
  type Period,
  type Person,
  type Resource,
  type Service,
} from "./api";

type Row = Period | Person | Service;
const days = [
  "Segunda-feira",
  "Terça-feira",
  "Quarta-feira",
  "Quinta-feira",
  "Sexta-feira",
  "Sábado",
  "Domingo",
];
const titles = {
  customers: "cliente",
  users: "administrador",
  services: "serviço",
  "business-hours": "período",
};

function describe(row: Row) {
  if ("opening_time" in row)
    return [
      days[row.day_of_week],
      row.opening_time.slice(0, 5) + " – " + row.closing_time.slice(0, 5),
    ];
  if ("price" in row)
    return [
      row.name,
      [money(row.price), row.duration_minutes + " min", row.description]
        .filter(Boolean)
        .join(" · "),
    ];
  return [row.name, [row.email, row.phone_number].filter(Boolean).join(" · ")];
}

export function Records({
  resource,
  userId,
}: {
  resource: Resource;
  userId: string;
}) {
  const [editing, setEditing] = useState<Row | "new" | null>(null);
  const [search, setSearch] = useState("");
  const { data, error, refetch } = useData<Row[]>(
    resource === "services" ? "services/all" : resource,
  );
  const save = useSave();
  const row = editing === "new" ? null : editing;
  const rows = data
    ?.filter((item) =>
      describe(item)
        .join(" ")
        .toLowerCase()
        .includes(search.trim().toLowerCase()),
    )
    .sort((a, b) =>
      "day_of_week" in a && "day_of_week" in b
        ? a.day_of_week - b.day_of_week ||
          a.opening_time.localeCompare(b.opening_time)
        : describe(a)[0].localeCompare(describe(b)[0], "pt-BR"),
    );
  if (error)
    return (
      <Button onClick={() => refetch()}>
        {error.message} Tentar novamente
      </Button>
    );
  if (!rows) return <p>Carregando…</p>;
  return (
    <>
      <div className="flex gap-3 justify-between flex-wrap">
        <Input
          className="max-w-sm"
          placeholder="Pesquisar…"
          aria-label="Pesquisar"
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
        <Button
          disabled={!!editing || save.isPending}
          onClick={() => setEditing("new")}
        >
          <Plus />
          Adicionar {titles[resource]}
        </Button>
      </div>
      {editing && (
        <form
          key={row?.id ?? "new"}
          className="rounded-xl border bg-card p-5 space-y-4"
          onSubmit={(event) => {
            event.preventDefault();
            const data: Record<string, unknown> = Object.fromEntries(
              new FormData(event.currentTarget),
            );
            for (const key of ["description", "phone_number"])
              if (data[key] === "") data[key] = null;
            for (const key of ["day_of_week", "duration_minutes"])
              if (key in data) data[key] = Number(data[key]);
            save.mutate(
              {
                path: row ? resource + "/" + row.id : resource,
                method: row ? "PATCH" : "POST",
                data,
              },
              { onSuccess: () => setEditing(null) },
            );
          }}
        >
          <h2 className="font-semibold">
            {row ? "Editar" : "Adicionar"} {titles[resource]}
          </h2>
          <fieldset
            disabled={save.isPending}
            className="grid gap-4 sm:grid-cols-2"
          >
            {resource === "business-hours" ? (
              <>
                <label>
                  Dia da semana
                  <select
                    name="day_of_week"
                    defaultValue={
                      row && "day_of_week" in row ? row.day_of_week : 0
                    }
                  >
                    {days.map((day, i) => (
                      <option key={day} value={i}>
                        {day}
                      </option>
                    ))}
                  </select>
                </label>
                <div className="grid grid-cols-2 gap-3">
                  <label>
                    Abertura
                    <Input
                      name="opening_time"
                      type="time"
                      required
                      defaultValue={
                        row && "opening_time" in row ? row.opening_time : ""
                      }
                    />
                  </label>
                  <label>
                    Fechamento
                    <Input
                      name="closing_time"
                      type="time"
                      required
                      defaultValue={
                        row && "closing_time" in row ? row.closing_time : ""
                      }
                    />
                  </label>
                </div>
              </>
            ) : (
              <>
                <label>
                  Nome
                  <Input
                    name="name"
                    required
                    minLength={2}
                    maxLength={150}
                    defaultValue={row && "name" in row ? row.name : ""}
                  />
                </label>
                {resource === "services" ? (
                  <>
                    <label>
                      Preço (R$)
                      <Input
                        name="price"
                        type="number"
                        min="0"
                        max="99999999.99"
                        step="0.01"
                        required
                        defaultValue={row && "price" in row ? row.price : ""}
                      />
                    </label>
                    <label>
                      Duração (min)
                      <Input
                        name="duration_minutes"
                        type="number"
                        min="1"
                        required
                        defaultValue={
                          row && "duration_minutes" in row
                            ? row.duration_minutes
                            : ""
                        }
                      />
                    </label>
                    <label>
                      Descrição (opcional)
                      <Input
                        name="description"
                        defaultValue={
                          row && "description" in row
                            ? (row.description ?? "")
                            : ""
                        }
                      />
                    </label>
                  </>
                ) : (
                  <>
                    <label>
                      E-mail
                      <Input
                        name="email"
                        type="email"
                        required
                        maxLength={255}
                        defaultValue={row && "email" in row ? row.email : ""}
                      />
                    </label>
                    <label>
                      Telefone (opcional)
                      <Input
                        name="phone_number"
                        type="tel"
                        pattern="[+][1-9][0-9]{1,14}"
                        title="Use o formato +5511999999999"
                        placeholder="+5511999999999"
                        defaultValue={
                          row && "phone_number" in row
                            ? (row.phone_number ?? "")
                            : ""
                        }
                      />
                    </label>
                    {resource === "users" && !row && (
                      <label>
                        Senha (mínimo de 8 caracteres)
                        <Input
                          name="password"
                          type="password"
                          autoComplete="new-password"
                          required
                          minLength={8}
                          maxLength={128}
                        />
                      </label>
                    )}
                  </>
                )}
              </>
            )}
          </fieldset>
          <div className="flex gap-2">
            <Button disabled={save.isPending}>Salvar</Button>
            <Button
              disabled={save.isPending}
              type="button"
              variant="outline"
              onClick={() => setEditing(null)}
            >
              Cancelar
            </Button>
          </div>
        </form>
      )}
      <div className="rounded-xl divide-y border bg-card">
        {!rows.length && (
          <p className="p-6 text-muted-foreground">
            Nenhum registro encontrado.
          </p>
        )}
        {rows.map((item) => {
          const [title, detail] = describe(item);
          return (
            <div
              key={item.id}
              className="p-4 flex flex-wrap gap-3 justify-between items-center"
            >
              <div className="min-w-0 wrap-anywhere">
                <h3 className="font-semibold">
                  {title}{" "}
                  {!item.is_active && (
                    <span className="text-muted-foreground">· Inativo</span>
                  )}
                </h3>
                <p className="text-sm text-muted-foreground">{detail}</p>
              </div>
              <div className="flex gap-2">
                <Button
                  size="sm"
                  variant="outline"
                  disabled={!!editing || save.isPending}
                  onClick={() => {
                    setEditing(item);
                    window.scrollTo(0, 0);
                  }}
                >
                  <Pencil />
                  Editar
                </Button>
                {item.id !== userId && (
                  <Button
                    size="sm"
                    variant="ghost"
                    disabled={!!editing || save.isPending}
                    onClick={() => {
                      if (
                        window.confirm(
                          (item.is_active ? "Desativar " : "Ativar ") +
                            title +
                            "?",
                        )
                      )
                        save.mutate({
                          path:
                            resource +
                            "/" +
                            item.id +
                            (item.is_active ? "/deactivate" : "/activate"),
                          method: "PATCH",
                        });
                    }}
                  >
                    {item.is_active ? "Desativar" : "Ativar"}
                  </Button>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </>
  );
}

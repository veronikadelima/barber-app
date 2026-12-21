import { useState } from "react";
import { Plus, CalendarDays, RefreshCw, Bot } from "lucide-react";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import {
  useData,
  useSave,
  money,
  type Appointment,
  type Person,
  type Service,
} from "./api";

const timeZone = "America/Sao_Paulo";
const dateKey = (date: Date) => date.toLocaleDateString("sv-SE", { timeZone });
const time = (date: string) =>
  new Date(date).toLocaleTimeString("pt-BR", {
    timeZone,
    hour: "2-digit",
    minute: "2-digit",
  });
type Availability = { slots: { start_at: string }[] };
const statuses = {
  CANCELLED: "Cancelado",
  COMPLETED: "Concluído",
  NO_SHOW: "Não compareceu",
  SCHEDULED: "Agendado",
};

export function Agenda() {
  const [date, setDate] = useState(() => dateKey(new Date()));
  const [booking, setBooking] = useState(false);
  const [service, setService] = useState("");
  const [search, setSearch] = useState("");
  const [future, setFuture] = useState(false);
  const [botOnly, setBotOnly] = useState(false);
  const [newClient, setNewClient] = useState(false);
  const appointments = useData<Appointment[]>(
    future ? "appointments" : "appointments/all",
  );
  const customers = useData<Person[]>("customers");
  const services = useData<Service[]>("services/all");
  const availability = useData<Availability>(
    "availability?service_id=" + service + "&date=" + date,
    booking && !!service && !!date,
  );
  const save = useSave();
  const failed = [appointments, customers, services].find((q) => q.error);
  if (failed)
    return (
      <div>
        {failed.error?.message}{" "}
        <Button onClick={() => failed.refetch()}>Tentar novamente</Button>
      </div>
    );
  if (!appointments.data || !customers.data || !services.data)
    return <p>Carregando agenda…</p>;
  const clients = new Map(customers.data.map((c) => [c.id, c.name]));
  const catalog = new Map(services.data.map((s) => [s.id, s.name]));
  const activeClients = customers.data.filter((c) => c.is_active);
  const activeServices = services.data.filter((s) => s.is_active);
  const items = appointments.data
    .filter(
      (a) =>
        (!botOnly || a.source === "CHATBOT") &&
        (!date || dateKey(new Date(a.start_at)) === date) &&
        [clients.get(a.customer_id), catalog.get(a.service_id)]
          .join(" ")
          .toLowerCase()
          .includes(search.toLowerCase()),
    )
    .sort((a, b) => {
      const delta = Date.parse(a.start_at) - Date.parse(b.start_at);
      return future || date ? delta : -delta;
    });
  const today = dateKey(new Date());
  return (
    <>
      <div className="flex flex-wrap items-center gap-2">
        <Input
          aria-label="Data da agenda"
          className="w-auto"
          type="date"
          value={date}
          min={booking ? today : undefined}
          disabled={save.isPending}
          onChange={(e) => {
            setFuture(false);
            setDate(e.target.value);
          }}
        />
        <Button
          variant={date === today ? "default" : "outline"}
          disabled={save.isPending}
          onClick={() => {
            setFuture(false);
            setDate(today);
          }}
        >
          Hoje
        </Button>
        {!booking && (
          <>
            <Button
              variant={future ? "default" : "outline"}
              aria-pressed={future}
              onClick={() => {
                setFuture(true);
                setDate("");
              }}
            >
              Próximos
            </Button>
            <Button
              variant={!future && !date ? "default" : "outline"}
              aria-pressed={!future && !date}
              onClick={() => {
                setFuture(false);
                setDate("");
              }}
            >
              Histórico completo
            </Button>
            <Button
              className="w-full sm:w-auto sm:ml-auto bg-brand text-brand-foreground hover:bg-brand/90"
              onClick={() => {
                if (date < today) setDate(today);
                setFuture(false);
                setBotOnly(false);
                setSearch("");
                setNewClient(!activeClients.length);
                setBooking(true);
              }}
            >
              <Plus />
              Novo agendamento
            </Button>
          </>
        )}
      </div>
      {booking ? (
        <form
          className="rounded-xl border bg-card p-5 space-y-4"
          onSubmit={(event) => {
            event.preventDefault();
            const fields = new FormData(event.currentTarget);
            save.mutate(
              {
                path: newClient ? "appointments/book" : "appointments",
                method: "POST",
                data: {
                  ...(newClient
                    ? {
                        customer: {
                          name: fields.get("name"),
                          email: fields.get("email"),
                          phone_number: fields.get("phone_number") || null,
                        },
                      }
                    : { customer_id: fields.get("customer_id") }),
                  service_id: service,
                  start_at: fields.get("start_at"),
                  notes: fields.get("notes") || null,
                },
              },
              { onSuccess: () => setBooking(false) },
            );
          }}
        >
          <h2 className="font-semibold">Novo agendamento</h2>
          {!activeServices.length && (
            <p>Cadastre ou ative um serviço na aba Serviços.</p>
          )}
          <label className="flex items-center gap-2">
            <input
              type="checkbox"
              checked={newClient}
              disabled={!activeClients.length || save.isPending}
              onChange={(event) => setNewClient(event.target.checked)}
            />
            Informar dados do cliente agora
          </label>
          <fieldset
            disabled={save.isPending}
            className="grid gap-4 sm:grid-cols-2"
          >
            {newClient ? (
              <>
                <label>
                  Nome do cliente
                  <Input name="name" required minLength={2} maxLength={150} />
                </label>
                <label>
                  E-mail
                  <Input name="email" type="email" required maxLength={255} />
                </label>
                <label>
                  Telefone (opcional)
                  <Input
                    name="phone_number"
                    type="tel"
                    pattern="[+][1-9][0-9]{1,14}"
                    title="Use o formato +5511999999999"
                    placeholder="+5511999999999"
                  />
                </label>
              </>
            ) : (
              <label>
                Cliente
                <select required name="customer_id" defaultValue="">
                  <option value="">Selecione o cliente</option>
                  {activeClients.map((c) => (
                    <option key={c.id} value={c.id}>
                      {c.name} · {c.phone_number || c.email}
                    </option>
                  ))}
                </select>
              </label>
            )}
            <label>
              Serviço
              <select
                required
                value={service}
                onChange={(e) => setService(e.target.value)}
              >
                <option value="">Selecione o serviço</option>
                {activeServices.map((s) => (
                  <option key={s.id} value={s.id}>
                    {s.name} · {s.duration_minutes} min · {money(s.price)}
                  </option>
                ))}
              </select>
            </label>
            <label>
              Observações (opcional)
              <Input name="notes" />
            </label>
            <fieldset className="sm:col-span-2" key={service + date}>
              <legend className="mb-2 text-sm font-medium">
                Horários livres · Brasília
              </legend>
              <p role="status" className="text-sm text-muted-foreground">
                {!service || !date
                  ? "Escolha a data e o serviço para consultar a agenda."
                  : availability.isLoading
                    ? "Buscando horários…"
                    : availability.data?.slots.length === 0
                      ? "Nenhum horário livre. Experimente outra data."
                      : null}
              </p>
              <div className="grid grid-cols-3 gap-2 sm:grid-cols-6 lg:grid-cols-9">
                {availability.data?.slots.map(({ start_at }) => (
                  <label key={start_at}>
                    <input
                      type="radio"
                      name="start_at"
                      required
                      value={start_at}
                      className="peer sr-only"
                    />
                    <span className="cursor-pointer rounded-lg border py-2 text-center tabular-nums hover:border-brand peer-checked:border-brand peer-checked:bg-brand peer-checked:text-brand-foreground peer-focus-visible:ring-2">
                      {time(start_at)}
                    </span>
                  </label>
                ))}
              </div>
            </fieldset>
          </fieldset>
          {availability.error && (
            <p role="alert">
              {availability.error.message}{" "}
              <Button
                type="button"
                variant="outline"
                onClick={() => availability.refetch()}
              >
                Tentar novamente
              </Button>
            </p>
          )}
          <div className="flex gap-2 flex-wrap">
            <Button
              disabled={
                save.isPending ||
                !availability.data?.slots.length ||
                availability.isFetching ||
                !!availability.error
              }
            >
              Confirmar agendamento
            </Button>
            <Button
              type="button"
              variant="outline"
              disabled={save.isPending}
              onClick={() => setBooking(false)}
            >
              Voltar
            </Button>
          </div>
        </form>
      ) : (
        <div className="flex flex-wrap gap-2">
          <Input
            className="min-w-44 flex-1"
            placeholder="Buscar cliente ou serviço"
            aria-label="Buscar na agenda"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
          <Button
            variant={botOnly ? "default" : "outline"}
            aria-pressed={botOnly}
            onClick={() => setBotOnly(!botOnly)}
          >
            <Bot /> Só chatbot
          </Button>
          <Button
            variant="outline"
            disabled={
              appointments.isFetching ||
              customers.isFetching ||
              services.isFetching
            }
            onClick={() => {
              void appointments.refetch();
              void customers.refetch();
              void services.refetch();
            }}
          >
            <RefreshCw /> Atualizar
          </Button>
        </div>
      )}
      <section className="border rounded-xl bg-card divide-y">
        <div className="flex items-center gap-3 p-5">
          <CalendarDays className="text-brand" />
          <h2 className="font-semibold">
            {date
              ? new Date(date + "T12:00:00-03:00").toLocaleDateString("pt-BR", {
                  timeZone,
                  weekday: "long",
                  day: "numeric",
                  month: "long",
                })
              : future
                ? "Próximos agendamentos"
                : "Histórico completo"}
          </h2>
          <span className="ml-auto text-sm text-muted-foreground">
            {items.length} {items.length === 1 ? "registro" : "registros"}
          </span>
        </div>
        {!items.length && (
          <p className="p-10 text-center text-muted-foreground">
            Nenhum agendamento encontrado.
          </p>
        )}
        {items.map((a) => (
          <article className="flex items-center gap-4 flex-wrap p-5" key={a.id}>
            <div className="tabular-nums">
              <strong>
                {time(a.start_at)} – {time(a.end_at)}
              </strong>
              {!date && (
                <p>
                  {new Date(a.start_at).toLocaleDateString("pt-BR", {
                    timeZone,
                  })}
                </p>
              )}
            </div>
            <div className="flex-1 min-w-40 wrap-anywhere">
              <h3 className="font-semibold">
                {clients.get(a.customer_id) ?? "Cliente indisponível"}
              </h3>
              <p className="text-muted-foreground text-sm">
                {catalog.get(a.service_id)} · {money(a.price)}
              </p>
              {a.source === "CHATBOT" && (
                <span className="inline-flex items-center gap-1 text-xs font-medium">
                  <Bot size={15} />
                  Chatbot
                </span>
              )}
              {a.notes && <p className="text-sm">{a.notes}</p>}
            </div>
            {a.status !== "SCHEDULED" ||
            Date.parse(a.start_at) <= appointments.dataUpdatedAt ? (
              <span className="text-muted-foreground">
                {a.status === "SCHEDULED"
                  ? "Horário iniciado"
                  : statuses[a.status]}
              </span>
            ) : (
              <>
                <span className="rounded-full bg-brand/20 px-3 py-1 text-xs">
                  Agendado
                </span>
                <Button
                  size="sm"
                  variant="outline"
                  disabled={save.isPending}
                  onClick={() => {
                    if (
                      window.confirm(
                        "Cancelar o atendimento de " +
                          clients.get(a.customer_id) +
                          " em " +
                          new Date(a.start_at).toLocaleDateString("pt-BR", {
                            timeZone,
                          }) +
                          " às " +
                          time(a.start_at) +
                          "?",
                      )
                    )
                      save.mutate({
                        path: "appointments/" + a.id,
                        method: "DELETE",
                      });
                  }}
                >
                  Cancelar
                </Button>
              </>
            )}
          </article>
        ))}
      </section>
    </>
  );
}
